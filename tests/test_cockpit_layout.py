"""Layout regression tests for the holographic web cockpit (index.html / style.css / app.js).

Pins the cockpit layout rules (project guidelines G-001..G-003, G-013):
  1. The bottom command strip holds reactor distribution on the left, skills in
     the middle, and radar settings above the Tactical Flight Log on the right, in
     one row, each with an icon and a hotkey. The log keeps a HIDE/SHOW button.
  2. The Chrono tick/time settings deck sits at the right upper corner, as the last
     block of the top status bar.
  3. The Commerce/Arsenal/Fleet terminal runs vertically (up to down) on the left
     side: a vertical tab rail with the active tab's content beside it.
The radar remains the center-column map; the right strip column keeps a separate radar
settings panel above the flight log.
"""

import re
import unittest
from html.parser import HTMLParser
from pathlib import Path

STATIC_DIR = Path(__file__).parent.parent / "voidfarer" / "static"
INDEX_HTML = STATIC_DIR / "index.html"
STYLE_CSS = STATIC_DIR / "style.css"
APP_JS = STATIC_DIR / "app.js"

VOID_ELEMENTS = {
    "area", "base", "br", "col", "embed", "hr", "img", "input",
    "link", "meta", "param", "source", "track", "wbr",
}

TAB_BUTTON_IDS = (
    "tabBtnMarket",
    "tabBtnArsenal",
    "tabBtnFleet",
    "tabBtnContracts",
    "tabBtnStory",
    "tabBtnFactions",
)

TAB_CONTENT_IDS = (
    "tabContentMarket",
    "tabContentArsenal",
    "tabContentFleet",
    "tabContentContracts",
    "tabContentStory",
    "tabContentFactions",
)


class _DomNode:
    """Minimal element tree node built from html.parser events."""

    def __init__(self, tag, attrs):
        self.tag = tag
        self.attrs = dict(attrs)
        self.children = []
        self.parent = None

    def find_by_id(self, element_id):
        if self.attrs.get("id") == element_id:
            return self
        for child in self.children:
            found = child.find_by_id(element_id)
            if found is not None:
                return found
        return None

    def ancestors(self):
        node = self.parent
        while node is not None:
            yield node
            node = node.parent

    def has_class(self, name):
        return name in (self.attrs.get("class") or "").split()


class _TreeBuilder(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = _DomNode("document", {})
        self.stack = [self.root]

    def _append(self, tag, attrs, closing):
        node = _DomNode(tag, attrs)
        node.parent = self.stack[-1]
        self.stack[-1].children.append(node)
        if not closing and tag not in VOID_ELEMENTS:
            self.stack.append(node)

    def handle_starttag(self, tag, attrs):
        self._append(tag, attrs, closing=False)

    def handle_startendtag(self, tag, attrs):
        self._append(tag, attrs, closing=True)

    def handle_endtag(self, tag):
        for index in range(len(self.stack) - 1, 0, -1):
            if self.stack[index].tag == tag:
                del self.stack[index:]
                return


class TestCockpitLayout(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        parser = _TreeBuilder()
        parser.feed(INDEX_HTML.read_text(encoding="utf-8"))
        parser.close()
        cls.dom = parser.root
        cls.css = STYLE_CSS.read_text(encoding="utf-8")
        cls.js = APP_JS.read_text(encoding="utf-8")

    def _rule_body(self, selector):
        match = re.search(re.escape(selector) + r"\s*\{([^}]*)\}", self.css)
        self.assertIsNotNone(match, f"missing CSS rule for {selector}")
        return match.group(1)

    def _ancestor_ids(self, node):
        return [ancestor.attrs.get("id") for ancestor in node.ancestors()]

    def _document_order(self):
        order = []

        def walk(node):
            node_id = node.attrs.get("id")
            if node_id:
                order.append(node_id)
            for child in node.children:
                walk(child)

        walk(self.dom)
        return order

    # --- Rule 1: telemetry log on the right of the top command strip, with a hide button ---

    def test_telemetry_log_sits_in_the_right_of_the_bottom_command_strip(self):
        log_panel = self.dom.find_by_id("logPanel")
        self.assertIsNotNone(log_panel, "telemetry log panel (#logPanel) missing from index.html")
        self.assertTrue(log_panel.has_class("log-panel"))
        self.assertIn("hudCommandStrip", self._ancestor_ids(log_panel),
                      "telemetry log must live in the bottom command strip")
        self.assertIn("hudStripRight", self._ancestor_ids(log_panel),
                      "telemetry log must sit in the right strip column")
        self.assertIsNone(log_panel.find_by_id("mapControlsPanel"),
                          "radar settings must not be nested inside the log panel")
        self.assertIsNotNone(log_panel.find_by_id("flightLogStream"),
                             "flight log stream must be inside the log panel")

    def test_command_strip_holds_combined_power_panel_and_right_column(self):
        strip = self.dom.find_by_id("hudCommandStrip")
        self.assertIsNotNone(strip, "command strip (#hudCommandStrip) missing")
        child_ids = [child.attrs.get("id") for child in strip.children]
        self.assertEqual(
            child_ids,
            ["panelReactor", "hudStripRight"],
            "strip order must be the combined power panel, then the radar/log column",
        )
        reactor = self.dom.find_by_id("panelReactor")
        self.assertIsNotNone(reactor.find_by_id("hudSkillsPanel"),
                             "abilities must live inside the combined power panel")
        self.assertRegex(
            self.css,
            r"\.hud-command-strip\s*\{[^}]*grid-template-columns:\s*minmax\(0,\s*2\.15fr\)\s*minmax\(280px,\s*1fr\)",
            "the combined power panel must take the wide column and radar/log the narrow column",
        )
        self.assertRegex(
            self.css,
            r"\.power-abilities-body\s*\{[^}]*grid-template-columns:\s*minmax\(0,\s*1\.18fr\)\s*minmax\(0,\s*0\.92fr\)",
            "reactor routing and abilities must share one two-section body",
        )
        self.assertRegex(
            self.css,
            r"\.hud-command-strip\s*\{[^}]*grid-row:\s*2",
            "the command strip must occupy the bottom grid row",
        )

    def test_source_order_keeps_the_strip_after_the_cockpit(self):
        order = self._document_order()
        self.assertLess(order.index("panelLeft"), order.index("panelCenter"))
        self.assertLess(order.index("panelCenter"), order.index("hudCommandStrip"),
                        "the strip must follow the cockpit in DOM order for accessibility")

    def test_radar_settings_sit_above_the_flight_log_but_are_separate(self):
        right = self.dom.find_by_id("hudStripRight")
        self.assertIsNotNone(right)
        child_ids = [child.attrs.get("id") for child in right.children]
        self.assertEqual(child_ids, ["mapControlsPanel", "logPanel"])
        self.assertIsNone(self.dom.find_by_id("panelRight"),
                          "the old right deck must be removed")

    def test_radar_zoom_controls_are_vertical_with_center_in_middle(self):
        zoom = [child.attrs.get("id") for child in self.dom.find_by_id("mapControlsPanel")
                .find_by_id("btnZoomIn").parent.children]
        self.assertEqual(zoom, ["btnZoomIn", "btnResetView", "btnZoomOut"])
        self.assertRegex(
            self.css,
            r"\.radar-zoom-stack\s*\{[^}]*flex-direction:\s*column",
            "the circular zoom controls must stack vertically",
        )
        html = INDEX_HTML.read_text(encoding="utf-8")
        self.assertIn(">+</button>", html)
        self.assertIn(">−</button>", html)
        self.assertNotIn("MOVE CLOSER", html)
        self.assertNotIn("MOVE OUTSIDE", html)
        self.assertRegex(
            self.css,
            r"\.radar-zoom-btn\s*\{[^}]*border-radius:\s*50%",
            "zoom buttons must be circular",
        )
        for button_id in ("btnZoomIn", "btnResetView", "btnZoomOut"):
            with self.subTest(button_id=button_id):
                self.assertIn(f'getElementById("{button_id}").addEventListener', self.js)

    def test_telemetry_log_carries_a_hide_button(self):
        log_panel = self.dom.find_by_id("logPanel")
        self.assertIsNotNone(log_panel)
        toggle = log_panel.find_by_id("btnToggleLog")
        self.assertIsNotNone(toggle, "telemetry log must carry a HIDE/SHOW button")

    def test_log_collapse_style_and_toggle_wiring_exist(self):
        self.assertRegex(self.css, r"\.log-panel\.log-collapsed[^{]*\{[^}]*display:\s*none")
        self.assertIn("btnToggleLog", self.js, "app.js must bind the log HIDE/SHOW button")
        self.assertIn("log-collapsed", self.js, "app.js must toggle the collapsed log class")

    # --- Rule 2: chrono deck pinned to the right upper corner ---

    def test_chrono_deck_is_the_last_block_of_the_top_bar(self):
        topbar = self.dom.find_by_id("hudTopBar")
        self.assertIsNotNone(topbar)
        self.assertTrue(topbar.children, "top bar must have content")
        last_child = topbar.children[-1]
        self.assertEqual(last_child.attrs.get("id"), "hudTimeDeck",
                         "the chrono/tick deck must sit at the far right of the top bar")
        self.assertTrue(last_child.has_class("hud-time-deck"))

    def test_chrono_deck_is_pushed_to_the_right_edge(self):
        deck_rule = self._rule_body(".hud-time-deck")
        self.assertIn("margin-left", deck_rule)
        self.assertIn("auto", deck_rule,
                      "the chrono deck must be pushed to the right edge of the top bar")

    # --- Rule 3: vertical Commerce/Arsenal/Fleet terminal on the left ---

    def test_terminal_lives_in_the_left_deck(self):
        left_deck = self.dom.find_by_id("panelLeft")
        self.assertIsNotNone(left_deck, "left terminal deck (#panelLeft) missing from index.html")
        self.assertTrue(left_deck.has_class("panel-left"))

        for tab_id in TAB_BUTTON_IDS:
            button = self.dom.find_by_id(tab_id)
            self.assertIsNotNone(button, f"missing tab button #{tab_id}")
            self.assertIn("panelLeft", self._ancestor_ids(button),
                          f"#{tab_id} must sit in the left terminal deck")

        for content_id in TAB_CONTENT_IDS:
            content = self.dom.find_by_id(content_id)
            self.assertIsNotNone(content, f"missing tab content #{content_id}")
            self.assertIn("panelLeft", self._ancestor_ids(content),
                          f"#{content_id} must sit in the left terminal deck")

    def test_terminal_uses_a_vertical_rail_beside_the_content(self):
        deck_rule = self._rule_body(".panel-left")
        self.assertIn("grid", deck_rule, "the left deck must lay the rail out beside the content")

        rail_rule = self._rule_body(".panel-left .deck-tabs-header")
        self.assertIn("column", rail_rule, "the tab rail must run vertically (up to down)")

    # --- Center column: radar map; reactor moved to the top command strip ---

    def test_center_column_keeps_radar_and_reactor_moves_to_bottom_strip(self):
        radar = self.dom.find_by_id("panelNav")
        reactor = self.dom.find_by_id("panelReactor")
        self.assertIn("panelCenter", self._ancestor_ids(radar),
                      "the radar must live in the center column")
        self.assertIn("hudCommandStrip", self._ancestor_ids(reactor),
                      "the reactor must live in the bottom command strip")
        self.assertRegex(
            self.css,
            r"\.panel-left\s*\{[^}]*grid-row:\s*1\s*/\s*span\s*2",
            "the left deck must span both rows so the strip starts beside it",
        )

    def test_context_alerts_live_in_the_center_column(self):
        for alert_id in ("combatCard", "anomalyCard"):
            alert = self.dom.find_by_id(alert_id)
            self.assertIsNotNone(alert, f"missing alert card #{alert_id}")
            self.assertIn("panelCenter", self._ancestor_ids(alert),
                          f"#{alert_id} must live in the center column")


class TestCadetTabLock(unittest.TestCase):
    """While the Cadet Academy runs only the five core terminal tabs show (ADR-297)."""

    @classmethod
    def setUpClass(cls):
        cls.js = APP_JS.read_text(encoding="utf-8")
        cls.css = STYLE_CSS.read_text(encoding="utf-8")

    def test_lock_hides_advanced_tabs_and_the_more_systems_button(self):
        self.assertIn(".deck-tabs-header.cadet-lock .deck-tab-btn[data-advanced=\"true\"]", self.css)
        self.assertIn(".deck-tabs-header.cadet-lock .deck-more-btn", self.css)

    def test_lock_follows_the_tutorial_state_and_guards_tab_switching(self):
        self.assertIn("setCadetTabLock(", self.js)
        self.assertIn("!tut.completed && !tut.skipped", self.js)
        self.assertIn("if (this.cadetTabLock && targetButton", self.js)
        self.assertIn("this.cadetTabLock && button", self.js)  # [ ] cycling skips locked tabs


class TestDockedHullRepairChip(unittest.TestCase):
    """A hurt hull offers a one-click drydock repair while docked (ADR-298)."""

    @classmethod
    def setUpClass(cls):
        cls.js = APP_JS.read_text(encoding="utf-8")
        cls.css = STYLE_CSS.read_text(encoding="utf-8")

    def test_docked_repair_wins_below_sixty_percent_out_of_combat(self):
        self.assertIn("hullPct <= 60 && !this.state.active_combat", self.js)
        self.assertIn("dock.docked", self.js)
        self.assertIn('this.setVitalAction(hullCard, true, () => this.handleRepair(), "Repair hull at dock");', self.js)
        self.assertIn('dockRepair ? "REPAIR" : "PATCH HULL"', self.js)

    def test_the_chip_never_crowds_out_the_hull_value(self):
        self.assertIn("#vitalHullCard.is-patchable #hullVal { flex: none; }", self.css)


class TestDeathInsuranceButton(unittest.TestCase):
    """The death screen offers the Coalition insurance rebuild (ADR-300)."""

    @classmethod
    def setUpClass(cls):
        cls.html = INDEX_HTML.read_text(encoding="utf-8")
        cls.js = APP_JS.read_text(encoding="utf-8")

    def test_button_is_first_in_the_death_options_and_hidden_by_default(self):
        options = self.html[self.html.index('class="death-options"'):]
        self.assertLess(options.index('id="btnDeathInsurance"'), options.index('id="btnDeathNewGame"'))
        self.assertIn('id="btnDeathInsurance" style="display: none;"', self.html)

    def test_button_follows_the_quote_and_claims_through_the_engineering_action(self):
        self.assertIn("const policy = this.state.insurance;", self.js)
        self.assertIn("policy && policy.available", self.js)
        self.assertIn("async handleInsuranceRebuild()", self.js)
        self.assertIn('JSON.stringify({ action: "insurance" })', self.js)
        self.assertIn("this.deathAcknowledged = false;", self.js)


class TestSellAllProfitableButton(unittest.TestCase):
    """COMMERCE offers SELL ALL PROFITABLE beside the filters toggle (ADR-303)."""

    @classmethod
    def setUpClass(cls):
        cls.html = INDEX_HTML.read_text(encoding="utf-8")
        cls.js = APP_JS.read_text(encoding="utf-8")
        cls.css = STYLE_CSS.read_text(encoding="utf-8")

    def test_button_shares_one_row_with_the_filters_toggle(self):
        toolbar = self.html[self.html.index('class="trade-toolbar"'):]
        toolbar = toolbar[:toolbar.index("</div>")]
        self.assertIn('id="btnSellAllProfitable"', toolbar)
        self.assertIn('id="btnToggleMarketFilters"', toolbar)
        self.assertIn(".trade-toolbar { display: flex;", self.css)

    def test_button_posts_the_sell_all_logistics_action_and_follows_the_hold(self):
        self.assertIn('JSON.stringify({ action: "sell_all" })', self.js)
        self.assertIn('"/api/logistics/action"', self.js)
        self.assertIn("this.btnSellAllProfitable.disabled", self.js)


class TestCustomsRiskBanner(unittest.TestCase):
    """COMMERCE warns about customs risk while contraband is held (ADR-305)."""

    @classmethod
    def setUpClass(cls):
        cls.html = INDEX_HTML.read_text(encoding="utf-8")
        cls.js = APP_JS.read_text(encoding="utf-8")
        cls.css = STYLE_CSS.read_text(encoding="utf-8")

    def test_banner_is_hidden_by_default_above_the_trade_toolbar(self):
        self.assertIn('id="customsRiskBanner" role="status" hidden', self.html)
        self.assertLess(self.html.index('id="customsRiskBanner"'), self.html.index('class="trade-toolbar"'))
        self.assertIn(".customs-risk-banner[hidden] { display: none; }", self.css)

    def test_banner_follows_the_customs_risk_quote(self):
        self.assertIn("const risk = this.state.customs_risk;", self.js)
        self.assertIn("this.customsRiskBanner.hidden = !risk;", self.js)
        self.assertIn("CUSTOMS RISK", self.js)
        self.assertIn("this.customsRiskBanner.title = risk.hint;", self.js)


class TestTradeTipLine(unittest.TestCase):
    """COMMERCE shows the best-trade tip and plots its destination (ADR-307)."""

    @classmethod
    def setUpClass(cls):
        cls.html = INDEX_HTML.read_text(encoding="utf-8")
        cls.js = APP_JS.read_text(encoding="utf-8")
        cls.css = STYLE_CSS.read_text(encoding="utf-8")

    def test_tip_is_a_hidden_button_above_the_trade_toolbar(self):
        self.assertIn('id="btnTradeTip" hidden', self.html)
        self.assertLess(self.html.index('id="btnTradeTip"'), self.html.index('class="trade-toolbar"'))
        self.assertIn(".trade-tip[hidden] { display: none; }", self.css)

    def test_tip_leads_with_the_margin_and_click_selects_the_destination(self):
        self.assertIn("const netMargin = tip.margin_net ?? net - tip.buy_price;", self.js)
        self.assertIn("`TIP +${netMargin} · ${tip.name} → ${tip.system_name}`", self.js)
        self.assertIn("handleTradeTipPlot()", self.js)
        self.assertIn("this.galaxySystems?.[tip.system_id]", self.js)

    def test_advice_blocks_live_in_their_own_method_not_the_table_renderer(self):
        table = self.js.split("    renderMarketTable() {", 1)[1].split("    renderTradeAdvice(", 1)[0]
        self.assertIn("this.renderTradeAdvice(allQuotes, cargo);", table)
        self.assertNotIn("this.btnTradeTip.textContent", table)


class TestCadetEarlyTabUnlock(unittest.TestCase):
    """SKILLS and CREW open at the first Pilot Mastery level-up during the academy (ADR-308)."""

    @classmethod
    def setUpClass(cls):
        cls.js = APP_JS.read_text(encoding="utf-8")
        cls.css = STYLE_CSS.read_text(encoding="utf-8")

    def test_threshold_is_the_first_level_up_and_marks_skills_and_crew(self):
        self.assertIn("const CADET_EARLY_TAB_LEVEL = 2;", self.js)
        self.assertIn("for (const button of [this.tabBtnSkills, this.tabBtnCrew])", self.js)
        self.assertIn('button.dataset.cadetUnlocked = early ? "true" : "false";', self.js)
        self.assertIn("Number((ship.mastery || {}).level || 1)", self.js)

    def test_unlocked_tabs_pass_the_switch_cycle_and_active_tab_guards(self):
        self.assertGreaterEqual(self.js.count('dataset.cadetUnlocked !== "true"'), 3)

    def test_css_keeps_the_rest_locked_and_shows_the_unlocked_pair(self):
        self.assertIn('[data-advanced="true"]:not([data-cadet-unlocked="true"])', self.css)
        self.assertIn('.deck-tab-btn[data-cadet-unlocked="true"] { display: inline-block; }', self.css)


class TestArriveNowButton(unittest.TestCase):
    """The radar target card offers ARRIVE NOW while a transit is underway (ADR-310)."""

    @classmethod
    def setUpClass(cls):
        cls.html = INDEX_HTML.read_text(encoding="utf-8")
        cls.js = APP_JS.read_text(encoding="utf-8")

    def test_button_is_hidden_by_default_next_to_the_transit_button(self):
        self.assertIn('id="btnArriveNow" style="display:none;"', self.html)
        self.assertLess(self.html.index('id="btnOrbitTarget"'), self.html.index('id="btnArriveNow"'))
        self.assertLess(self.html.index('id="btnArriveNow"'), self.html.index('id="btnQuantumTarget"'))

    def test_button_follows_the_active_travel_for_any_target_type(self):
        self.assertIn('this.btnArriveNow.style.display = travel ? "inline-block" : "none";', self.js)
        self.assertIn("`ARRIVE NOW (${eta}T)`", self.js)

    def test_click_posts_the_arrive_flight_action_and_applies_state_even_when_interrupted(self):
        self.assertIn('JSON.stringify({ action: "arrive" })', self.js)
        self.assertIn('"/api/flight/action"', self.js)
        self.assertIn("if (json.state) this.state = json.state;", self.js)


class TestMultiHopRouteButton(unittest.TestCase):
    """A distant star offers PLOT ROUTE & JUMP through the existing route and navigate endpoints (ADR-311)."""

    @classmethod
    def setUpClass(cls):
        cls.js = APP_JS.read_text(encoding="utf-8")

    def test_non_adjacent_star_shows_hops_and_fuel_and_blocks_when_short(self):
        self.assertIn("if (!isConn && s.id !== curSys.id) {", self.js)
        self.assertIn("`PLOT ROUTE & JUMP (${route.jumps} HOPS · ${need} FUEL)`", self.js)
        self.assertIn("`ROUTE NEEDS ${need} FUEL (HAVE ${fuel})`", self.js)
        self.assertIn('"PLOTTING ROUTE..."', self.js)

    def test_route_is_fetched_from_the_route_endpoint_and_cached_briefly(self):
        self.assertIn('apiFetch("/api/route"', self.js)
        self.assertIn("Date.now() - cached.at < 5000", self.js)

    def test_click_navigates_only_when_the_star_is_not_adjacent(self):
        self.assertIn('adjacent ? "/api/jump" : "/api/navigate"', self.js)
        self.assertIn("{ system_id: this.selectedTarget.id }", self.js)


class TestCleanViewHotkey(unittest.TestCase):
    """V toggles a clean radar view and the rail advertises it (ADR-312)."""

    @classmethod
    def setUpClass(cls):
        cls.js = APP_JS.read_text(encoding="utf-8")
        cls.css = STYLE_CSS.read_text(encoding="utf-8")

    def test_hotkey_calls_the_toggle(self):
        self.assertIn('} else if (hotkey === "v") {', self.js)
        self.assertIn("this.toggleCleanView();", self.js)

    def test_toggle_covers_the_four_panels_and_restores_only_what_was_open(self):
        block = self.js.split("    toggleCleanView() {", 1)[1].split("    nudgeReactorPower(", 1)[0]
        for flag in ("drawer-collapsed", "reactor-collapsed", "skills-collapsed", "log-collapsed"):
            self.assertIn(flag, block)
        self.assertIn("this._cleanViewRestore = open;", block)
        self.assertIn("if (!isOpen(panels[name])) panels[name][2]();", block)

    def test_rail_hint_lists_the_key(self):
        self.assertIn("V    CLEAN VIEW", self.css)


class TestLockedTabRedirect(unittest.TestCase):
    """A control that asks for a locked terminal shows PLAYER and says why (ADR-313)."""

    @classmethod
    def setUpClass(cls):
        cls.js = APP_JS.read_text(encoding="utf-8")

    def test_switch_hands_locked_tabs_to_the_redirect_helper(self):
        self.assertIn("if (this.cadetTabLock && targetButton && this.redirectLockedTab(tabName, targetButton, options)) return;", self.js)

    def test_helper_explains_then_shows_player_without_looping(self):
        block = self.js.split("    redirectLockedTab(tabName, targetButton, options) {", 1)[1].split("    switchRightTab(", 1)[0]
        self.assertIn("[ACADEMY] That terminal unlocks after the Cadet Academy; showing PLAYER instead.", block)
        self.assertIn('if (tabName !== "player") this.switchRightTab("player", options);', block)
        self.assertIn('targetButton.dataset.cadetUnlocked !== "true"', block)


class TestStagedTabUnlocks(unittest.TestCase):
    """After the academy, EMPIRE, CAPTAINS and DEPOT wait for Pilot Mastery 3 (ADR-336)."""

    @classmethod
    def setUpClass(cls):
        cls.html = INDEX_HTML.read_text(encoding="utf-8")
        cls.js = APP_JS.read_text(encoding="utf-8")
        cls.css = STYLE_CSS.read_text(encoding="utf-8")

    def test_three_late_tabs_are_hidden_by_a_css_mastery_lock(self):
        self.assertIn("const LATE_TAB_MASTERY = 3;", self.js)
        self.assertIn('const LATE_TAB_IDS = ["empire", "ai", "depot"];', self.js)
        self.assertIn('.deck-tabs-header .deck-tab-btn[data-mastery-locked="true"] { display: none !important; }',
                      self.css)

    def test_the_count_and_cycle_follow_the_available_tabs(self):
        self.assertIn("applyTabUnlocks(masteryLevel = null)", self.js)
        self.assertIn("if (button.dataset.masteryLocked !== \"true\") available += 1;", self.js)
        self.assertIn("button.dataset.masteryLocked === \"true\"", self.js)
        self.assertIn("const blocked = Boolean(button) && (button.dataset.masteryLocked === \"true\"", self.js)

    def test_a_locked_tab_request_explains_the_mastery_rule(self):
        self.assertIn('if (targetButton && targetButton.dataset.masteryLocked === "true"', self.js)
        self.assertIn("[MASTERY] That terminal opens at Pilot Mastery 3; showing PLAYER instead.", self.js)

    def test_the_veteran_setting_persists_and_reapplies(self):
        self.assertIn('id="settingUnlockTabs"', self.html)
        self.assertIn('"settingUnlockTabs",', self.js)
        self.assertIn("this.unlockAllTabs = profile.unlockTabs === true;", self.js)
        self.assertIn("this.unlockAllTabs = document.getElementById(\"settingUnlockTabs\")?.checked === true;", self.js)
        self.assertIn("unlockTabs: this.unlockAllTabs,", self.js)
        self.assertIn("settingUnlockTabs: this.unlockAllTabs,", self.js)

    def test_constructor_defaults_cannot_clobber_the_loaded_setting(self):
        # loadSettings() runs before the rail fields; a field initializer after it would
        # silently reset a persisted veteran preference (ADR-338).
        self.assertNotIn("this.unlockAllTabs = false;", self.js)


class TestRailUnlockNotices(unittest.TestCase):
    """The growing rail explains itself once per real transition (ADR-337)."""

    @classmethod
    def setUpClass(cls):
        cls.js = APP_JS.read_text(encoding="utf-8")

    def test_graduation_explains_more_systems_once(self):
        self.assertIn("if (this._academyWasLocked === true && !this.cadetTabLock) {", self.js)
        self.assertIn("[RAIL] Advanced terminals are under MORE SYSTEMS;", self.js)
        self.assertIn("this._academyWasLocked = this.cadetTabLock;", self.js)

    def test_late_unlock_is_announced_only_on_the_transition(self):
        self.assertIn("if (this._lateTabsUnlocked === false && lateAvailable) {", self.js)
        self.assertIn("[RAIL] EMPIRE, CAPTAINS and DEPOT terminals are unlocked.", self.js)
        self.assertIn("this._lateTabsUnlocked = lateAvailable;", self.js)


class TestGalaxySeedControls(unittest.TestCase):
    """The galaxy seed is shown with a COPY button and can be chosen on a new game (ADR-315)."""

    @classmethod
    def setUpClass(cls):
        cls.html = INDEX_HTML.read_text(encoding="utf-8")
        cls.js = APP_JS.read_text(encoding="utf-8")

    def test_player_tab_shows_the_seed_with_a_copy_button(self):
        player = self.html[self.html.index('id="tabContentPlayer"'):]
        self.assertLess(player.index('id="galaxySeedValue"'), player.index('id="characterProfile"'))
        self.assertIn('id="btnCopySeed"', player)
        self.assertIn("this.state.galaxy_seed", self.js)
        self.assertIn("navigator.clipboard.writeText(seed)", self.js)

    def test_creation_step_one_offers_an_optional_seed_and_random(self):
        step = self.html[self.html.index('id="charStep1"'):self.html.index('id="btnCharNext1"')]
        self.assertIn('id="charSeed"', step)
        self.assertIn('id="btnSeedRandom"', step)

    def test_a_valid_seed_is_sent_and_blank_keeps_the_standard_galaxy(self):
        self.assertIn("order.seed = Number(seedText);", self.js)
        self.assertIn("{1,9}$/.test(seedText)", self.js)


class TestHotkeyWhisper(unittest.TestCase):
    """A one-time log tip teaches the tab shortcuts after three tab clicks (ADR-316)."""

    @classmethod
    def setUpClass(cls):
        cls.js = APP_JS.read_text(encoding="utf-8")

    def test_clicks_on_the_tab_header_are_counted(self):
        self.assertIn('document.getElementById("deckTabsHeader")?.addEventListener("click"', self.js)
        self.assertIn('event.target.closest(".deck-tab-btn")', self.js)

    def test_the_tip_fires_on_the_third_click_once_per_profile_and_names_the_keys(self):
        block = self.js.split("    noteTabClick() {", 1)[1].split("    async copyGalaxySeed() {", 1)[0]
        self.assertIn("if (this._tabClicks < 3) return;", block)
        self.assertIn('"voidfarer_tip_tab_keys"', block)
        self.assertIn("this._tabTipShown", block)
        for key in ("[ and ]", "backslash", "V for a clean radar view"):
            self.assertIn(key, block)
        self.assertGreaterEqual(block.count("catch (e)"), 2)  # storage failures never break the cockpit


class TestQuickStartArchetypes(unittest.TestCase):
    """Character creation opens with three one-click archetypes (ADR-318)."""

    @classmethod
    def setUpClass(cls):
        cls.html = INDEX_HTML.read_text(encoding="utf-8")
        cls.js = APP_JS.read_text(encoding="utf-8")

    def test_quick_start_sits_above_basic_info_and_is_hidden_until_populated(self):
        step = self.html[self.html.index('id="charStep1"'):]
        self.assertIn('id="quickStart" hidden', step)
        self.assertLess(step.index('id="quickStartButtons"'), step.index("<h3>BASIC INFO</h3>"))

    def test_buttons_come_from_the_engine_archetype_list(self):
        self.assertIn("this.renderQuickStart(meta.archetypes || []);", self.js)
        self.assertIn("button.dataset.archetype = entry.id;", self.js)

    def test_a_click_fills_origin_and_skills_then_launches_with_the_archetype_tag(self):
        block = self.js.split("this.startArchetype = function(entry) {", 1)[1][:500]
        self.assertIn("this.charAttrs = { ...entry.skills };", block)
        self.assertIn("this.charArchetype = entry.id;", block)
        self.assertIn("return this.createCharacter();", block)
        self.assertIn("order.profile.archetype = this.charArchetype;", self.js)
        self.assertIn("this.charArchetype = null;", self.js)


class TestMissionPins(unittest.TestCase):
    """CONTRACTS opens with one pinned card answering what the captain is working toward (ADR-319)."""

    @classmethod
    def setUpClass(cls):
        cls.html = INDEX_HTML.read_text(encoding="utf-8")
        cls.js = APP_JS.read_text(encoding="utf-8")

    def test_card_is_hidden_by_default_above_the_refresh_button(self):
        panel = self.html[self.html.index('id="tabContentContracts"'):]
        self.assertIn('id="missionPins" hidden', panel)
        self.assertLess(panel.index('id="missionPins"'), panel.index('id="btnRefreshContracts"'))

    def test_card_prefers_the_academy_then_the_campaign_and_adds_the_next_payout(self):
        block = self.js.split("    renderMissionPins() {", 1)[1].split("    plotSystemOnMap(", 1)[0]
        self.assertLess(block.index("ACADEMY "), block.index("CAMPAIGN"))
        self.assertIn("NEXT PAYOUT", block)
        self.assertIn("(b.progress / b.target_count) - (a.progress / a.target_count)", block)
        self.assertIn('id="btnPinPlot"', block)

    def test_contracts_render_draws_the_card_and_plotting_selects_the_system(self):
        self.assertIn("this.renderMissionPins();", self.js)
        plot = self.js.split("    plotSystemOnMap(systemId) {", 1)[1][:400]
        self.assertIn('this.selectedType = "system";', plot)

    def test_the_helpers_stay_outside_the_fleet_renderer_window(self):
        window = self.js.split("    renderFleet() {", 1)[1].split("    renderContracts() {", 1)[0]
        self.assertNotIn("renderMissionPins", window)


class TestMoreSystemsButtonFits(unittest.TestCase):
    """The MORE SYSTEMS rail button keeps its count visible at laptop width (ADR-320, ADR-333)."""

    def test_button_uses_tight_padding_and_no_letter_spacing(self):
        css = STYLE_CSS.read_text(encoding="utf-8")
        block = css.split(".panel-left .deck-more-btn {", 1)[1].split("}", 1)[0]
        self.assertIn("padding: 3px 5px;", block)
        self.assertIn("letter-spacing: 0;", block)
        self.assertIn("white-space: nowrap;", block)

    def test_a_later_override_tightens_the_rail_budget_for_the_measured_shortfall(self):
        css = STYLE_CSS.read_text(encoding="utf-8")
        self.assertIn(
            ".panel-left .deck-more-btn { padding-left: 2px; padding-right: 2px; }\n"
            ".panel-left .deck-more-count { margin-left: 1px; }",
            css,
        )


class TestRepairAllOutpostsButton(unittest.TestCase):
    """EMPIRE offers one button for several raid-damaged outposts (ADR-322)."""

    @classmethod
    def setUpClass(cls):
        cls.html = INDEX_HTML.read_text(encoding="utf-8")
        cls.js = APP_JS.read_text(encoding="utf-8")

    def test_button_is_hidden_by_default_above_the_outpost_list(self):
        self.assertIn('id="btnRepairAllOutposts" hidden', self.html)
        self.assertLess(self.html.index('id="btnRepairAllOutposts"'), self.html.index('id="outpostList"'))

    def test_it_appears_only_for_two_or_more_damaged_outposts_and_posts_the_empire_action(self):
        block = self.js.split("    renderRepairAllOutposts(outposts) {", 1)[1].split("    async copyGalaxySeed() {", 1)[0]
        self.assertIn("Number(o.integrity || 0) < 100", block)
        self.assertIn("button.hidden = damaged.length < 2;", block)
        self.assertIn('"/api/empire/action", { action: "outpost_repair_all" }', block)
        self.assertIn("this.renderRepairAllOutposts(outposts);", self.js)


class TestOutpostRowsFit(unittest.TestCase):
    """Outpost rows wrap inside the drawer instead of clipping their buttons (ADR-323)."""

    def test_list_column_can_shrink_and_rows_and_actions_wrap(self):
        css = STYLE_CSS.read_text(encoding="utf-8")
        self.assertIn(".outpost-list { grid-template-columns: minmax(0, 1fr); }", css)
        self.assertIn(".outpost-row { flex-wrap: wrap; }", css)
        self.assertIn(".outpost-row > span:first-child { flex: 1 1 150px; min-width: 0; }", css)
        self.assertRegex(css, r"\.outpost-row-actions \{[^}]*flex-wrap: wrap")


class TestRailTabTargetSize(unittest.TestCase):
    """Compact-height rail tabs still meet the 24px minimum click target (ADR-324)."""

    def test_short_viewport_rule_keeps_tabs_at_24px_and_drops_the_group_gap(self):
        css = STYLE_CSS.read_text(encoding="utf-8")
        block = css.split("@media (max-height: 800px) {"+chr(10)+"  .panel-left .deck-tabs-header", 1)[1][:600]
        self.assertIn(".panel-left .deck-tab-btn { min-height: 24px;", block)
        self.assertIn(".panel-left .deck-tab-btn:nth-child(4n) { margin-bottom: 0; }", block)
        self.assertNotIn("min-height: 23px", block)


class TestTerminalClickTargets(unittest.TestCase):
    """Trade, tip and harvest buttons keep the 24px minimum click target (ADR-325)."""

    @classmethod
    def setUpClass(cls):
        cls.css = STYLE_CSS.read_text(encoding="utf-8")

    def test_final_rule_sets_the_minimum_for_the_flagged_controls(self):
        self.assertIn(".btn-trade, #btnHarvestFleet, .trade-tip { min-height: 24px; }", self.css)

    def test_compact_market_rule_no_longer_shrinks_trade_buttons_below_it(self):
        self.assertIn(".market-table .btn-trade { min-height: 24px; padding: 1px 4px; }", self.css)
        self.assertNotIn(".market-table .btn-trade { min-height: 22px;", self.css)


class TestRemainingClickTargets(unittest.TestCase):
    """Every compact-height 22px interactive control is lifted to the 24px minimum (ADR-326)."""

    def test_final_rule_lists_the_target_surface_fleet_and_skill_controls(self):
        css = STYLE_CSS.read_text(encoding="utf-8")
        for selector in (".surface-op-side .btn-hud", ".fleet-ship-card > .ship-actions .btn-hud",
                         ".target-disclosure-toggle", ".surface-site-chip", ".surface-disclosure-toggle",
                         ".skill-row .skill-train-btn", ".skills-card-toggle"):
            self.assertIn(selector, css.rsplit("ADR-325", 1)[1], selector)
        tail = css.rsplit("ADR-325", 1)[1]
        self.assertIn("{ min-height: 24px; }", tail)


class TestAutoStaffButton(unittest.TestCase):
    """CREW offers one button that seats the best officer at every station (ADR-328)."""

    @classmethod
    def setUpClass(cls):
        cls.html = INDEX_HTML.read_text(encoding="utf-8")
        cls.js = APP_JS.read_text(encoding="utf-8")
        cls.css = STYLE_CSS.read_text(encoding="utf-8")

    def test_button_sits_between_the_crew_summary_and_the_roster_toggle(self):
        crew = self.html[self.html.index('id="tabContentCrew"'):]
        self.assertLess(crew.index('id="crewSummary"'), crew.index('id="btnAutoStaff"'))
        self.assertLess(crew.index('id="btnAutoStaff"'), crew.index('id="btnToggleCrewRoster"'))
        self.assertIn("#btnRepairAllOutposts, #btnAutoStaff { width: 100%;", self.css)

    def test_click_posts_the_autostaff_crew_action_and_redraws_the_roster(self):
        block = self.js.split("    async handleAutoStaff() {", 1)[1].split("    async copyGalaxySeed() {", 1)[0]
        self.assertIn('"/api/crew/action"', block)
        self.assertIn('JSON.stringify({ action: "autostaff" })', block)
        self.assertIn("if (json.state) this.state = json.state;", block)
        self.assertIn('if (this.activeRightTab === "crew") this.renderCrew();', block)
        self.assertIn('document.getElementById("btnAutoStaff")?.addEventListener("click"', self.js)


class TestRefitDamagedButton(unittest.TestCase):
    """FLEET offers one button that refits every worn drone (ADR-331)."""

    @classmethod
    def setUpClass(cls):
        cls.html = INDEX_HTML.read_text(encoding="utf-8")
        cls.js = APP_JS.read_text(encoding="utf-8")
        cls.css = STYLE_CSS.read_text(encoding="utf-8")

    def test_button_is_hidden_by_default_above_the_drone_roster(self):
        self.assertIn('id="btnRefitDamaged" hidden', self.html)
        self.assertLess(self.html.index('id="btnRefitDamaged"'), self.html.index('id="fleetRoster"'))

    def test_it_appears_only_for_two_or_more_worn_drones_and_posts_the_fleet_action(self):
        block = self.js.split("    renderRefitDamaged(drones) {", 1)[1].split("    async copyGalaxySeed() {", 1)[0]
        self.assertIn("Number(d.integrity || 0) <= 40", block)
        self.assertIn("button.hidden = worn.length < 2;", block)
        self.assertIn('"/api/fleet/action", { action: "refit_damaged" }', block)
        self.assertIn("this.renderRefitDamaged(drones);", self.js)

    def test_the_refit_price_comes_from_the_snapshot(self):
        block = self.js.split("    renderRefitDamaged(drones) {", 1)[1].split("    async copyGalaxySeed() {", 1)[0]
        self.assertIn("drone_refit_cost", block,
                      "the label and tooltip read the engine's published refit price")

    def test_it_gets_the_same_full_width_treatment_and_stays_hidden_when_flagged(self):
        self.assertIn("#btnRefitDamaged { width: 100%; margin: 6px 0; }", self.css)
        self.assertIn("#btnRefitDamaged[hidden] { display: none; }", self.css)


    def test_the_trade_guide_focuses_the_guided_commodity(self):
        block = self.js.split('step.id === "step_trade"', 1)[1].split("step_drone", 1)[0]
        self.assertIn("data-comm", block,
                      "focus must land on the guided commodity's own BUY control")
        self.assertNotIn(".btn-market-buy", block,
                         "the old selector matches nothing in the rendered table")


class TestTargetCardTooltip(unittest.TestCase):
    """The distance line's tooltip must follow the selected target (ADR-598)."""

    @classmethod
    def setUpClass(cls):
        cls.js = APP_JS.read_text(encoding="utf-8")

    def test_every_target_distance_branch_owns_its_tooltip(self):
        # Only the body branch sets the orbit-radius tooltip; the captain, transit
        # and system branches must clear it or the stale tooltip survives.
        lines = self.js.splitlines()
        sites = [i for i, line in enumerate(lines) if "this.targetDist.textContent =" in line]
        self.assertEqual(len(sites), 4)
        for i in sites:
            window = chr(10).join(lines[i:i + 2])
            self.assertIn(
                "this.targetDist.title =",
                window,
                f"line {i + 1} changes the distance text without setting or clearing its tooltip",
            )


if __name__ == "__main__":
    unittest.main()

class TestCockpitRuntimeContracts(unittest.TestCase):
    """Static regression checks for runtime wiring that the DOM structure cannot exercise."""

    @classmethod
    def setUpClass(cls):
        cls.js = APP_JS.read_text(encoding="utf-8")

    def test_pointer_coordinates_are_scaled_to_canvas_space(self):
        self.assertIn("pointerToCanvas(e)", self.js)
        self.assertIn("this.pointerToCanvas(e)", self.js)
        self.assertIn("this.canvas.width / Math.max(1, rect.width)", self.js)

    def test_drag_suppresses_the_following_click(self):
        self.assertIn("this.suppressClick", self.js)
        self.assertIn("this.dragMoved", self.js)

    def test_preload_renderers_guard_against_missing_state(self):
        for method in ("renderMarketTable", "renderArsenal", "renderFleet", "renderContracts", "renderTalentBranches", "renderRelics", "renderFactions", "drawGalaxyView", "updateTargetCard"):
            self.assertRegex(
                self.js,
                rf"{method}\([^)]*\) \{{\s*if \(!this\.state\) return;",
                f"{method} must return before dereferencing state",
            )

    def test_power_sliders_sync_from_authoritative_state(self):
        self.assertIn("syncPowerSlidersFromState()", self.js)
        self.assertIn("this.powerDirty", self.js)
        self.assertIn("this.syncPowerSlidersFromState();", self.js)

    def test_cargo_meter_uses_manifest_volume(self):
        self.assertIn("this.state.inventory_manifest", self.js)
        self.assertIn("item.total_volume", self.js)

    def test_scan_sound_reads_discovery_contract(self):
        self.assertIn("const discovery = json.discovery || {};", self.js)
        self.assertIn("discovery.relic", self.js)
        self.assertIn("discovery.near_miss", self.js)

    def test_canvas_uses_literal_colors_not_css_variables(self):
        self.assertNotRegex(self.js, r"ctx\.(?:strokeStyle|fillStyle) = \"var\(--neon")
        self.assertIn('ctx.strokeStyle = "#7fb7c9"', self.js)
        self.assertIn('ctx.fillStyle = "#8fbf9f"', self.js)

    def test_chrono_displays_calendar_date(self):
        self.assertIn("DATE ${t.date", self.js)
        self.assertIn("DATE 01.01.3042", INDEX_HTML.read_text(encoding="utf-8"))

class TestFrontierCockpitUI(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.html = INDEX_HTML.read_text(encoding="utf-8")
        cls.js = APP_JS.read_text(encoding="utf-8")
        cls.css = STYLE_CSS.read_text(encoding="utf-8")

    def test_main_menu_and_windows_exist(self):
        for marker in ("mainMenuOverlay", "settingsOverlay", "btnMenuSave", "btnMenuLoad", "btnMenuDelete", "btnMenuNew"):
            self.assertIn(f'id="{marker}"', self.html)
        for marker in ("skillsPerksBranches", "skillsTalentPoints", "relicsGrid"):
            self.assertIn(f'id="{marker}"', self.html)
        self.assertNotIn('id="perksOverlay"', self.html,
                         "pilot perks must be inline in the Skills tab, not a duplicate overlay")
        self.assertNotIn('id="btnOpenPerks"', self.html,
                         "pilot perks must not have a top-bar shortcut duplicating the Skills tab")

    def test_frontier_tabs_and_radar_overlay_exist(self):
        for marker in ("tabBtnQuests", "tabBtnAI", "tabBtnDepot", "tabBtnMessages", "viewOrbitBtn", "viewGalaxyBtn", "btnToggleGrid", "btnToggleLabels", "btnLandTarget", "targetGravity", "quickScanBtn"):
            self.assertIn(f'id="{marker}"', self.html)

    def test_frontier_renderers_are_wired(self):
        for method in ("renderQuests", "renderAICaptains", "renderDepots", "renderMessages", "renderSkillsPerks", "renderTalentBranches", "renderRelics", "handleUnlockPerk", "startTravelAnimation", "menuAction", "handleLandAction"):
            self.assertIn(method, self.js)

    def test_esc_key_toggles_main_menu(self):
        self.assertIn("Escape", self.js)
        self.assertIn("toggleMainMenu", self.js)
        self.assertIn("ESC", self.html)

    def test_menu_resume_closes_without_reload(self):
        at = self.js.find("btnMenuResume")
        self.assertGreaterEqual(at, 0)
        end = self.js.find("});", at)
        self.assertGreater(end, at)
        block = self.js[at:end]
        self.assertIn("/api/load", block)
        self.assertIn("Flight resumed.", block)

    def test_multiple_save_slots_ui_exists(self):
        for marker in ("saveSlotInput", "saveSlotsList"):
            self.assertIn(f'id="{marker}"', self.html)
        for method in ("fetchSaves", "renderSaveSlots", "/api/saves"):
            self.assertIn(method, self.js)

    def test_nav_radar_orbital_map_is_full_viewport_background(self):
        self.assertRegex(
            self.css,
            r"\.canvas-radar-container\.radar-background-layer\s*\{[^}]*position:\s*fixed[^}]*inset:\s*0[^}]*width:\s*100vw[^}]*height:\s*100vh[^}]*z-index:\s*0",
        )
        self.assertIn("radar-background-layer", self.html)
        self.assertRegex(
            self.css,
            r"\.panel-center\s*\{[^}]*backdrop-filter:\s*none[^}]*pointer-events:\s*none",
        )
        self.assertIn("resizeRadarCanvas", self.js)

    def test_radar_background_is_black(self):
        self.assertIn(".canvas-radar-container { background: #000; }", self.css)

class TestCockpitEscaping(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.js = APP_JS.read_text(encoding="utf-8")

    def test_dynamic_server_data_is_escaped(self):
        for marker in (
            "this.escapeHtml(q.name)",
            "this.escapeHtml(u.name)",
            "this.escapeHtml(c.title)",
            "this.escapeHtml(t.name)",
            "this.escapeHtml(r.name)",
            "this.escapeHtml(tx.message)",
            "this.escapeHtml(f.name)",
            "this.escapeHtml(c.name)",
        ):
            self.assertIn(marker, self.js)

    def test_faction_colors_are_whitelisted(self):
        self.assertIn("safeColor(value", self.js)
        self.assertIn("this.safeColor(f.primary_color)", self.js)

class TestSleekHUDDeclutter(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.html = INDEX_HTML.read_text(encoding="utf-8")
        cls.js = APP_JS.read_text(encoding="utf-8")
        cls.css = STYLE_CSS.read_text(encoding="utf-8")

    def test_nav_radar_header_is_transparent_on_map_label(self):
        self.assertRegex(
            self.css,
            r"\.nav-panel\s*>\s*\.panel-header\s*\{[^}]*background:\s*transparent[^}]*border:\s*none[^}]*backdrop-filter:\s*none[^}]*pointer-events:\s*none",
            "NAV-radar header must float transparently on the map without a bulky box",
        )

    def test_grid_and_label_buttons_are_bound_exactly_once(self):
        self.assertEqual(self.js.count('this.btnToggleGrid.addEventListener("click"'), 1,
                         "GRID must toggle once per click, not twice")
        self.assertEqual(self.js.count('this.btnToggleLabels.addEventListener("click"'), 1,
                         "LABELS must toggle once per click, not twice")

    def test_quick_scan_is_bound_exactly_once(self):
        self.assertEqual(
            self.js.count('this.quickScanBtn.addEventListener("click"'),
            1,
            "a single sensor-scan click must dispatch exactly one scan action",
        )

    def test_left_terminal_is_collapsible_drawer(self):
        self.assertRegex(
            self.css,
            r"\.panel-left\.drawer-collapsed\s*\.terminal-content-stack\s*\{[^}]*display:\s*none",
            "terminal content stack must be hidden when left drawer is collapsed",
        )
        # Panel starts expanded by default (no drawer-collapsed class), but supports collapsing
        self.assertIn('class="deck-panel panel-left"', self.html)
        self.assertIn("drawer-collapsed", self.js)
        self.assertIn("this.panelLeft", self.js)

    def test_bottom_strip_log_is_compact_and_keeps_its_controls(self):
        self.assertRegex(
            self.css,
            r"\.hud-command-strip\s+\.flight-log-stream\s*\{[^}]*height:\s*96px",
            "the strip flight log must use the reduced 96px height",
        )
        self.assertIn("btnToggleLog", self.js)
        self.assertIn("clearLogBtn", self.js)

    def test_ability_strip_has_icons_hotkeys_and_use_wiring(self):
        self.assertIn('id="hudSkillsPanel"', self.html)
        self.assertIn('id="hudSkillsGrid"', self.html)
        self.assertIn("renderSkillsQuickPanel", self.js)
        self.assertIn("useAbilityQuick", self.js)
        self.assertIn("ABILITY_ORDER", self.js)
        self.assertIn("ABILITY_META", self.js)
        self.assertIn("SKILL_HOTKEYS", self.js)
        self.assertIn("data-train-skill", self.js)
        self.assertIn("TRAIN 1 SP", self.js)
        self.assertIn("reportProblem", self.js)
        self.assertIn("deathAcknowledged", self.js)
        self.assertIn('role="status" aria-live="polite"', self.html)
        self.assertNotIn("Spend points with SHIFT+1..6", self.html)
        self.assertIn("SHIFT+1..6 // K HIDE // TRAIN", self.html)
        self.assertNotIn('id="hudSkillsPoints"', self.html)
        self.assertNotIn('id="characterSkills"', self.html,
                         "the PLAYER tab must no longer own a skills summary")

    def test_reactor_mode_and_vent_buttons_are_wired(self):
        self.assertIn('querySelectorAll(".reactor-mode-btn")', self.js)
        self.assertIn('addEventListener("click", () => this.handleReactorMode', self.js)
        self.assertIn('addEventListener("click", () => this.handleReactorVent', self.js)

    def test_cockpit_uses_themed_cursor_assets(self):
        for name in ("cursor-default.svg", "cursor-pointer.svg", "cursor-crosshair.svg"):
            with self.subTest(asset=name):
                self.assertTrue((STATIC_DIR / name).exists(), f"missing themed cursor {name}")
        self.assertIn('url("cursor-default.svg")', self.css)
        self.assertIn('url("cursor-pointer.svg")', self.css)
        self.assertIn('url("cursor-crosshair.svg")', self.css)

    def test_command_strip_hotkeys_are_wired(self):
        for token in ('hotkey === "p"', 'hotkey === "k"', 'hotkey === "l"',
                      'e.shiftKey && /^Digit[1-6]$/', 'KeyQ', 'KeyW', 'KeyE', 'KeyR'):
            with self.subTest(token=token):
                self.assertIn(token, self.js)
        self.assertIn('this.btnToggleSkills.addEventListener', self.js)
        self.assertIn('id="btnToggleSkills"', INDEX_HTML.read_text(encoding="utf-8"))

class TestExpandableReactorAndVitalsAlignment(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.html = INDEX_HTML.read_text(encoding="utf-8")
        cls.js = APP_JS.read_text(encoding="utf-8")
        cls.css = STYLE_CSS.read_text(encoding="utf-8")
        parser = _TreeBuilder()
        parser.feed(cls.html)
        parser.close()
        cls.dom = parser.root

    def test_reactor_panel_has_toggle_button_and_collapse_wiring(self):
        reactor = self.dom.find_by_id("panelReactor")
        self.assertIsNotNone(reactor, "reactor sub-panel (#panelReactor) missing")
        self.assertLess(self.html.index('id="hudCommandStrip"'), self.html.index('id="panelReactor"'),
                        "the reactor must live in the top command strip")
        toggle = reactor.find_by_id("btnToggleReactor")
        self.assertIsNotNone(toggle, "reactor must have a HIDE/SHOW button (#btnToggleReactor)")
        self.assertRegex(
            self.css,
            r"\.reactor-panel\.reactor-collapsed\s*\.power-matrix[^{]*\{[^}]*display:\s*none",
            "reactor power matrix must be hidden when reactor is collapsed",
        )
        self.assertIn("btnToggleReactor", self.js, "app.js must bind the reactor toggle button")
        self.assertIn("reactor-collapsed", self.js, "app.js must toggle reactor-collapsed class")

    def test_topbar_actions_line_appears_before_vitals_row(self):
        topbar = self.dom.find_by_id("hudTopBar")
        self.assertIsNotNone(topbar)
        classes = [child.attrs.get("class", "") for child in topbar.children]
        actions_idx = next((i for i, c in enumerate(classes) if "hud-top-actions" in c), -1)
        vitals_idx = next((i for i, c in enumerate(classes) if "vitals-row" in c), -1)
        self.assertNotEqual(actions_idx, -1, "hud-top-actions missing from topbar")
        self.assertNotEqual(vitals_idx, -1, "vitals-row missing from topbar")
        self.assertLess(actions_idx, vitals_idx, "sound fx/actions line must be placed before vitals row")

    def test_vital_stat_cards_have_equal_size_styling(self):
        self.assertRegex(
            self.css,
            r"\.vital-card\s*\{[^}]*flex:\s*1\s+1\s+0",
            "vital cards must have equal flex distribution",
        )
        self.assertRegex(
            self.css,
            r"\.vital-card\s*\{[^}]*height:\s*44px[^}]*box-sizing:\s*border-box",
            "vital cards must have equal height and box-sizing",
        )

class TestSingleLineVitalsAndDistanceParity(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.html = INDEX_HTML.read_text(encoding="utf-8")
        cls.js = APP_JS.read_text(encoding="utf-8")
        cls.css = STYLE_CSS.read_text(encoding="utf-8")

    def test_topbar_and_vitals_wrap_on_narrow_viewports(self):
        self.assertRegex(
            self.css,
            r"\.hud-topbar\s*\{[^}]*flex-wrap:\s*wrap",
            "hud-topbar must wrap onto multiple lines on narrow viewports",
        )
        self.assertRegex(
            self.css,
            r"\.vitals-row\s*\{[^}]*flex-wrap:\s*wrap",
            "vitals-row must wrap onto multiple lines on narrow viewports",
        )

    def test_vital_cards_match_chrono_box_height(self):
        self.assertRegex(
            self.css,
            r"\.hud-time-deck\s*\{[^}]*height:\s*44px[^}]*box-sizing:\s*border-box",
            "hud-time-deck must match vital card 44px height and border-box sizing",
        )

    def test_orbit_button_uses_timed_transit(self):
        self.assertIn("TRANSIT & ORBIT (${estTicks}T)", self.js)
        self.assertNotIn("btnSublightTarget", self.js)
        self.assertIn('id="transitPlan"', self.html)
        self.assertIn("/api/travel/preview", self.js)
        self.assertIn("refreshTransitPreview", self.js)
        self.assertIn("COURSE PLOT", self.js)
        self.assertIn("transit-plan-risk", self.js)

    def test_radar_backdrop_is_cached(self):
        self.assertIn("ensureRadarBackdrop", self.js)
        self.assertIn("drawImage(this.radarBackdrop", self.js)

    def test_idle_radar_frames_are_throttled(self):
        self.assertIn("IDLE_FRAME_MS", self.js)
        self.assertIn("timestamp - lastDraw >= IDLE_FRAME_MS", self.js)
        self.assertIn("state?.time?.is_paused", self.js)

    def test_orbits_fit_the_visible_radar(self):
        self.assertRegex(self.js, r"orbitFitScale\(bodies\)\s*\{")
        self.assertIn("const auScale = this.orbitFitScale(bodies);", self.js)
        self.assertIn("Math.min(rect.w, rect.h)", self.js,
                      "orbit fit must use the visible map rectangle, not the full viewport")

    def test_radar_labels_are_collision_placed_inside_the_map(self):
        self.assertIn("placeRadarLabel", self.js)
        self.assertIn("_radarLabelBoxes", self.js)
        self.assertIn("box.x + box.w > rect.x + rect.w", self.js,
                      "labels must be rejected when they leave the visible radar")

    def test_canvas_labels_use_a_loaded_console_font(self):
        self.assertFalse("Share Tech Mono" in self.js, "canvas cannot rely on an unloaded font")
        self.assertIn("'Cascadia Mono', Consolas, monospace", self.js)

    def test_diplomacy_war_lookup_compares_ids_instead_of_using_in(self):
        self.assertNotIn(" in (w.attacker_id", self.js,
                         "JS `in` needs an object; war IDs are strings")
        self.assertIn(
            'w.attacker_id === "sol_coalition" || w.defender_id === "sol_coalition"',
            self.js,
        )

class TestArsenalParityAndBulkDepotUI(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.html = INDEX_HTML.read_text(encoding="utf-8")
        cls.js = APP_JS.read_text(encoding="utf-8")
        cls.css = STYLE_CSS.read_text(encoding="utf-8")

    def test_arsenal_contains_shipyard_and_weapons_containers(self):
        self.assertIn('id="shipyardChassisList"', self.html)
        self.assertIn('id="weaponsBayList"', self.html)

    def test_app_wires_chassis_and_weapon_commissioning(self):
        self.assertIn("handleCommissionChassis", self.js)
        self.assertIn("/api/shipyard/chassis", self.js)
        self.assertIn("handleInstallWeapon", self.js)
        self.assertIn("/api/weapons/install", self.js)
        self.assertIn("handleSetPrimaryWeapon", self.js)
        self.assertIn("/api/weapons/set", self.js)

    def test_depots_support_bulk_actions(self):
        self.assertIn("WITHDRAW ALL", self.js)
        self.assertIn("DEPOSIT ALL", self.js)
        self.assertIn("SELL ALL", self.js)

    def test_glassmorphic_styles_for_showroom_and_weapons(self):
        self.assertIn(".chassis-showroom", self.css)
        self.assertIn(".weapons-bay", self.css)
        self.assertIn(".chassis-card", self.css)
        self.assertIn(".weapon-card", self.css)


class TestStoryAndVoidCockpit(unittest.TestCase):
    """Story branching UI and the Hollow Between void traversal panel."""

    @classmethod
    def setUpClass(cls):
        parser = _TreeBuilder()
        parser.feed(INDEX_HTML.read_text(encoding="utf-8"))
        parser.close()
        cls.dom = parser.root
        cls.html = INDEX_HTML.read_text(encoding="utf-8")
        cls.js = APP_JS.read_text(encoding="utf-8")
        cls.css = STYLE_CSS.read_text(encoding="utf-8")

    def test_story_tab_holds_objectives_choices_and_void_panel(self):
        story_tab = self.dom.find_by_id("tabContentStory")
        self.assertIsNotNone(story_tab, "story tab (#tabContentStory) missing")
        for element_id in ("storyObjectivesBox", "storyObjectivesList", "voidTraversePanel", "voidStatusBadge", "voidBody"):
            node = story_tab.find_by_id(element_id)
            self.assertIsNotNone(node, f"#{element_id} missing from the story tab")

    def test_story_section_source_order(self):
        order = []
        for element_id in ("storySynopsisText", "storyObjectivesBox", "storyChoiceContainer", "voidTraversePanel", "transmissionsStream"):
            index = self.html.find(f'id="{element_id}"')
            self.assertGreaterEqual(index, 0, f"#{element_id} missing from index.html")
            order.append(index)
        self.assertEqual(order, sorted(order), "story tab sections are out of order")

    def test_app_wires_void_endpoints_and_renders(self):
        self.assertIn("renderVoid", self.js)
        self.assertIn("handleVoidDive", self.js)
        self.assertIn("handleVoidEmerge", self.js)
        self.assertIn("/api/void/dive", self.js)
        self.assertIn("/api/void/emerge", self.js)
        self.assertIn("void-transit", self.js, "app.js must toggle the void transit radar overlay class")

    def test_locked_story_choices_render_disabled_with_reasons(self):
        self.assertIn("story-choice-locked", self.js)
        self.assertIn("card.disabled = true", self.js)
        self.assertIn("choice-lock-reason", self.js)
        self.assertIn("story_status", self.js, "renderStory must consume the story_status objective payload")

    def test_unresolved_choices_do_not_preview_their_outcome(self):
        # The outcome fields are stripped from the client catalog (ADR-465), so the
        # card must not read them; only the resolved recap may show an outcome
        # (ADR-484/485).
        self.assertNotIn("c.consequence_summary", self.js)
        self.assertNotIn("c.outcome_text", self.js)
        self.assertIn("choice-consequence-preview", self.js)
        self.assertIn("recap.outcome_text", self.js)

    def test_the_cockpit_reads_the_commander_name_from_state(self):
        # A custom commander must never be addressed as someone else (ADR-466).
        self.assertNotIn("Commander Astraea", self.js)
        self.assertNotIn("Commander Astraea", self.html)
        self.assertIn("vistaShip", self.js)
        self.assertIn("commander_name", self.js)
        self.assertIn('id="vistaShip"', self.html)

    def test_the_first_engagement_hint_is_one_time(self):
        # The first intercept explains the core actions once, then never again
        # (ADR-469); the flag is browser-local, not save state.
        self.assertIn('id="combatFirstHint"', self.html)
        self.assertIn("FIRST ENGAGEMENT", self.html)
        self.assertIn("SHIELD OVERCHARGE", self.html)
        self.assertIn("combatFirstHint", self.js)
        self.assertIn("vfCombatHintSeen", self.js)
        self.assertIn(".combat-first-hint", self.css)

    def test_an_unreadable_save_slot_is_visible_and_not_loadable(self):
        # A slot with two bad copies must stay deletable/overwritable instead of
        # vanishing from the list (ADR-481).
        self.assertIn('s.health === "corrupt"', self.js)
        self.assertIn("UNREADABLE", self.js)
        self.assertIn("save-slot-corrupt", self.js)
        self.assertIn(".save-slot-item.corrupt", self.css)
        self.assertIn("BACKUP", self.js)

    def test_the_act_recap_card_is_local_and_dismissible(self):
        # The recap names the resolved decision and its payoff, and dismissal is a
        # browser-local key per chapter so it never returns on reload (ADR-485).
        self.assertIn('id="storyRecapCard"', self.html)
        self.assertIn("ACT RECAP", self.html)
        self.assertIn("btnDismissStoryRecap", self.html)
        self.assertIn("renderStoryRecap", self.js)
        self.assertIn("vfRecapDismissed", self.js)
        self.assertIn(".story-recap-card", self.css)

    def test_the_current_transmission_is_named_without_opening_the_archive(self):
        # Story F6: name who is talking on screen while the full archive stays behind
        # the beginner-compaction disclosure (ADR-486).
        self.assertIn('id="storyLatestTransmission"', self.html)
        self.assertIn('id="storyLatestSpeaker"', self.html)
        self.assertIn('id="storyLatestText"', self.html)
        self.assertIn("LATEST TRANSMISSION", self.js)
        self.assertIn(".story-latest-transmission", self.css)
        self.assertIn('id="transmissionsDetails" hidden', self.html,
                      "the archive keeps the beginner-compaction default")
        self.assertIn("TARGET: SOL", self.html)
        self.assertNotIn("TARGET: ALPHA CENTAURI", self.html)

    def test_the_hud_keeps_the_mission_pins_live(self):
        # The pins and the NEXT OBJECTIVE strip exist in the markup, but they only
        # refreshed when CONTRACTS rendered, so the "always visible" objective was
        # hidden until the player opened the tab (ADR-471).
        start = self.js.index("    renderHUD() {")
        rest = self.js[start + len("    renderHUD() {"):]
        boundary = re.search(r"\n    (?:async )?[a-zA-Z_]\w*\(", rest)
        hud = rest[:boundary.start()] if boundary else rest
        self.assertIn("renderMissionPins()", hud,
                      "every HUD refresh must update the pins and the objective strip")
        self.assertIn('id="objectiveStrip"', self.html)
        self.assertIn('data-testid="objective-strip"', self.html)

    def test_void_and_locked_choice_styles_exist(self):
        for selector in (".void-traverse-panel", ".story-objectives-box", ".story-choice-locked", "body.void-transit"):
            self.assertIn(selector, self.css, f"missing CSS rule for {selector}")


class TestCrewSimulationCockpit(unittest.TestCase):
    """Living crew telemetry: morale bars, shore leave, and cash-flow readouts."""

    @classmethod
    def setUpClass(cls):
        parser = _TreeBuilder()
        parser.feed(INDEX_HTML.read_text(encoding="utf-8"))
        parser.close()
        cls.dom = parser.root
        cls.html = INDEX_HTML.read_text(encoding="utf-8")
        cls.js = APP_JS.read_text(encoding="utf-8")
        cls.css = STYLE_CSS.read_text(encoding="utf-8")

    def test_crew_tab_holds_cashflow_shore_and_roster(self):
        crew_tab = self.dom.find_by_id("tabContentCrew")
        self.assertIsNotNone(crew_tab, "crew tab (#tabContentCrew) missing")
        for element_id in ("crewCashFlow", "crewShoreRow", "btnShoreLeave", "crewRoster", "crewAssignments"):
            node = crew_tab.find_by_id(element_id)
            self.assertIsNotNone(node, f"#{element_id} missing from the crew tab")

    def test_crew_section_source_order(self):
        order = []
        for element_id in ("crewCashFlow", "crewRoster", "crewShoreRow", "crewAssignments"):
            index = self.html.find(f'id="{element_id}"')
            self.assertGreaterEqual(index, 0, f"#{element_id} missing from index.html")
            order.append(index)
        self.assertEqual(order, sorted(order), "crew tab sections are out of order")

    def test_app_wires_shore_leave_and_morale_bars(self):
        self.assertIn("handleShoreLeave", self.js)
        self.assertIn("/api/crew/shore", self.js)
        self.assertIn("crew-morale-bar", self.js)
        self.assertIn("crew-morale-critical", self.js)
        self.assertIn("cash_flow", self.js, "renderCrew must consume the cash-flow payload")

    def test_crew_simulation_styles_exist(self):
        for selector in (".crew-cashflow-row", ".crew-shore-row", ".crew-morale-bar", ".crew-morale-fill"):
            self.assertIn(selector, self.css, f"missing CSS rule for {selector}")



class TestLeftTerminalLedger(unittest.TestCase):
    """Left terminal: one visible tab on load, keyboard tab cycling, and two-line ledger records."""

    @classmethod
    def setUpClass(cls):
        parser = _TreeBuilder()
        parser.feed(INDEX_HTML.read_text(encoding="utf-8"))
        parser.close()
        cls.dom = parser.root
        cls.js = APP_JS.read_text(encoding="utf-8")
        cls.css = STYLE_CSS.read_text(encoding="utf-8")

    def _tab_contents(self, node):
        if node.has_class("tab-content"):
            yield node
        for child in node.children:
            yield from self._tab_contents(child)

    def test_only_the_player_tab_is_visible_before_scripts_run(self):
        visible = [node.attrs.get("id") for node in self._tab_contents(self.dom)
                   if "display: none" not in (node.attrs.get("style") or "")]
        self.assertEqual(visible, ["tabContentPlayer"])

    def test_bracket_keys_cycle_terminal_tabs(self):
        self.assertIn("cycleTerminalTab", self.js)
        self.assertIn('"BracketLeft"', self.js)
        self.assertIn('"BracketRight"', self.js)

    def test_ledger_records_use_three_column_two_line_grid(self):
        match = re.search(r"--ledger-record-cols:\s*([^;]+);", self.css)
        self.assertIsNotNone(match, "missing --ledger-record-cols token")
        tracks = re.findall(r"\w+\([^)]*\)|\S+", match.group(1))
        self.assertEqual(len(tracks), 3, "ledger records use icon | body | value/action")
        for selector in (".contract-card", ".drone-card", ".fleet-ship-card", ".fleet-procurement-row"):
            self.assertIn(selector, self.css)

    def test_outliner_label_stays_on_one_line(self):
        rules = re.findall(r"\.panel-left \.deck-tabs-header::before\s*\{([^}]*)\}", self.css)
        self.assertTrue(any("white-space: nowrap" in body for body in rules))


class TestMarketBulkTrading(unittest.TestCase):
    """Commerce tab: lot selector, max orders and cost-basis feedback."""

    @classmethod
    def setUpClass(cls):
        parser = _TreeBuilder()
        parser.feed(INDEX_HTML.read_text(encoding="utf-8"))
        parser.close()
        cls.dom = parser.root
        cls.js = APP_JS.read_text(encoding="utf-8")

    def test_lot_selector_sits_in_the_market_tab(self):
        market = self.dom.find_by_id("tabContentMarket")
        bar = market.find_by_id("marketLotBar")
        self.assertIsNotNone(bar, "#marketLotBar missing from the market tab")
        lots = [child.attrs.get("data-lot") for child in bar.children if child.tag == "button"]
        self.assertEqual(lots, ["1", "5", "10", "max"])

    def test_max_orders_and_cost_basis_reach_the_api(self):
        self.assertIn("max: true", self.js)
        self.assertIn("cargo_avg_cost", self.js)
        self.assertIn("max_buy", self.js)


class TestSettingsConsoleQoL(unittest.TestCase):
    """Settings console: volume, gameplay automation, interface memory, controls and reset."""

    SETTING_IDS = ("settingVolume", "settingAutoPause", "settingAutoClaim", "settingTradeLot", "settingRememberTab")

    @classmethod
    def setUpClass(cls):
        parser = _TreeBuilder()
        parser.feed(INDEX_HTML.read_text(encoding="utf-8"))
        parser.close()
        cls.dom = parser.root
        cls.js = APP_JS.read_text(encoding="utf-8")

    def test_new_settings_live_in_the_settings_overlay_and_are_wired(self):
        overlay = self.dom.find_by_id("settingsOverlay")
        for element_id in self.SETTING_IDS + ("btnResetSettings", "settingsControls"):
            self.assertIsNotNone(overlay.find_by_id(element_id), f"#{element_id} missing from settings")
        for element_id in self.SETTING_IDS + ("btnResetSettings",):
            self.assertIn(f'"{element_id}"', self.js, f"#{element_id} is not wired in app.js")

    def test_every_sound_goes_through_the_master_gain(self):
        self.assertNotIn("gain.connect(this.ctx.destination)", self.js)
        self.assertIn("setVolume", self.js)


class TestCockpitPolling(unittest.TestCase):
    """Client polling contract: cached catalogs, lite payloads, adaptive cadence, guarded rebuilds."""

    @classmethod
    def setUpClass(cls):
        cls.js = APP_JS.read_text(encoding="utf-8")

    def test_every_api_call_goes_through_the_catalog_aware_wrapper(self):
        raw = re.findall(r"await fetch\(([^)]*)\)", self.js)
        self.assertEqual(raw, ['"/api/catalogs"'], "only loadCatalogs may bypass apiFetch")
        self.assertIn('"X-VoidFarer-Catalogs"', self.js)

    def test_poll_cadence_follows_the_chrono(self):
        self.assertIn("schedulePoll", self.js)
        self.assertIn("pollInterval", self.js)
        self.assertNotRegex(self.js, r"setInterval\([^)]*refreshState")

    def test_open_tab_is_not_rebuilt_under_a_pressed_pointer(self):
        self.assertIn("terminalBusy()", self.js)
        self.assertIn('"pointerdown"', self.js)


class TestCommandStripFit(unittest.TestCase):
    """G-005/G-013 at every width, and power routing that works without a hidden APPLY button."""

    @classmethod
    def setUpClass(cls):
        cls.css = STYLE_CSS.read_text(encoding="utf-8")
        cls.js = APP_JS.read_text(encoding="utf-8")

    def _last(self, selector, prop):
        values = re.findall(re.escape(selector) + r"\s*\{[^}]*?" + prop + r":\s*([^;]+);", self.css)
        self.assertTrue(values, f"no {prop} for {selector}")
        return values[-1].strip()

    def test_strip_stays_beside_a_full_height_terminal(self):
        self.assertEqual(self._last(".hud-command-strip", "grid-column"), "2 / -1")
        self.assertEqual(self._last(".panel-left", "grid-row"), "1 / span 2")

    def test_strip_panels_are_not_capped_at_210px(self):
        self.assertEqual(self._last(".hud-strip-panel", "max-height"), "none")

    def test_power_sliders_and_presets_commit_without_the_apply_button(self):
        self.assertIn('addEventListener("change", () => this.commitPowerRoute())', self.js)
        self.assertGreaterEqual(self.js.count("this.commitPowerRoute();"), 3, "each preset commits")


class TestStrategicGalaxyMap(unittest.TestCase):
    """Galaxy map: faction territory, war fronts and legend, fitted to the visible map area."""

    @classmethod
    def setUpClass(cls):
        cls.js = APP_JS.read_text(encoding="utf-8")

    def test_map_views_share_one_visible_area_centre(self):
        self.assertIn("mapCenter()", self.js)
        self.assertNotIn("this.viewW / 2 + this.panX", self.js)

    def test_territory_is_cached_and_drawn_from_politics(self):
        self.assertIn("galactic_politics", self.js)
        self.assertIn("this.territoryKey !== key", self.js, "territory must be cached, not rebuilt every frame")
        self.assertIn("drawPoliticsLegend", self.js)
        self.assertIn("war.fronts", self.js)

    def test_galaxy_has_a_nebula_layer_and_seeded_star_rays(self):
        self.assertIn("drawGalaxyNebula(ctx, transform, now)", self.js)
        # The glyph colour is a variable so the SECURITY lens can recolour stars
        # without a second draw call (ADR-491).
        self.assertIn("this.drawStarGlyph(ctx, sx, sy, radius, glyphColor, s.id, now)", self.js)
        self.assertIn('s.color || "#6fc3d7"', self.js)
        self.assertIn("const ray", self.js)
        self.assertIn("dust lane", self.js.lower())

class TestCelestialModels(unittest.TestCase):
    """Procedural celestial models: their own module, loaded before the cockpit, sprites cached."""

    @classmethod
    def setUpClass(cls):
        cls.html = INDEX_HTML.read_text(encoding="utf-8")
        cls.js = APP_JS.read_text(encoding="utf-8")
        cls.celestial = (STATIC_DIR / "celestial.js").read_text(encoding="utf-8")

    def test_renderer_loads_before_the_cockpit(self):
        self.assertLess(self.html.index('src="celestial.js"'), self.html.index('src="app.js"'))
        self.assertIn("new window.CelestialRenderer()", self.js)

    def test_every_generated_body_type_has_a_model(self):
        body_types = (
            "terrestrial", "oceanic", "super_earth", "savanna", "tundra", "desert_world", "barren", "ice_world",
            "lava_world", "volcanic", "toxic", "gas_giant", "ringed_giant", "ice_giant", "ring_world",
            "dyson_sphere", "orbital_station", "research_outpost", "quantum_relay", "solar_collector",
            "black_hole", "wormhole", "asteroid_belt",
        )
        for body_type in body_types:
            self.assertTrue(body_type in self.celestial, f"no model for {body_type}")

    def test_surface_sprites_are_cached(self):
        self.assertIn("this.sprites.get(key)", self.celestial)
        self.assertIn("bodyDisplayRadius(b)", self.js, "drawing and hit tests share one body size")

    def test_body_limb_follows_the_star(self):
        self.assertIn("drawLimb(ctx, x, y, r, lightAngle)", self.celestial)
        self.assertNotIn("this.limb(ctx, R)", self.celestial,
                         "the baked highlight must not contradict the terminator")

    def test_ship_models_cover_hull_classes(self):
        self.assertIn('variant = "standard"', self.celestial)
        for variant in ("freighter", "fighter", "explorer", "stealth", "capital"):
            self.assertTrue(variant in self.celestial, f"no ship model for {variant}")

    def test_cloud_bands_drift_over_time(self):
        self.assertIn("drawCloudDrift", self.celestial)
        self.assertIn("this.drawCloudDrift(ctx, body, x, y, r, now)", self.celestial)

    def test_rocky_worlds_turn_slowly(self):
        self.assertIn("SURFACE_SPIN_PERIOD_MS", self.celestial)
        self.assertIn("surfaceSpin(body, now)", self.celestial)
        self.assertIn("this.surfaceSpin(body, now)", self.celestial)
        # Giants keep their static bands; only rocky surfaces turn.
        self.assertIn("if (!ROCKY_STYLES[body.body_type]) return 0;", self.celestial)
        # Polar caps stay with the axis instead of rotating with the terrain.
        self.assertIn("this.drawCaps(ctx, x, y, r)", self.celestial)
        self.assertNotIn("ctx.ellipse(0, -R * 0.95", self.celestial)


class TestGraphicsAssets(unittest.TestCase):
    """Browser identity and galaxy texture assets."""

    @classmethod
    def setUpClass(cls):
        cls.html = INDEX_HTML.read_text(encoding="utf-8")
        cls.js = APP_JS.read_text(encoding="utf-8")
        cls.css = STYLE_CSS.read_text(encoding="utf-8")

    def test_favicon_is_linked_and_present(self):
        self.assertIn("favicon.svg", self.html)
        path = STATIC_DIR / "favicon.svg"
        self.assertTrue(path.exists(), "favicon.svg is missing")
        self.assertIn("viewBox", path.read_text(encoding="utf-8"))

    def test_territory_has_a_cached_hatch_pattern(self):
        self.assertIn("createPattern", self.js)
        self.assertIn("source-atop", self.js)

    def test_no_color_emoji_remain_in_the_cockpit(self):
        combined = self.html + self.js
        color = sorted({ch for ch in combined if ord(ch) >= 0x1F000})
        self.assertFalse(color, f"color emoji remain: {color}")

    def test_territory_raster_uses_finer_cells(self):
        self.assertIn("this.viewW / 960", self.js)
        self.assertIn("Math.max(2, Math.round(this.viewW / 960))", self.js)

    def test_badge_dot_colors_are_all_styled(self):
        for name in ("dot-cyan", "dot-red", "dot-purple"):
            self.assertIn(
                f".{name} {{ background: var(--neon-",
                self.css,
                f"{name} must use a palette token instead of falling back to the default dot color",
            )

    def test_hud_text_meets_the_twelve_pixel_readability_floor(self):
        selectors = (
            ".vital-label", ".vital-subtext", ".vital-icon",
            ".cadet-pip", ".cadet-pip-divider",
            ".salvage-rewards-row", ".subsystem-title", ".btn-subsystem",
            ".fabrication-header", ".btn-fabricate",
            ".subsystem-gauge .gauge-label", ".subsystem-gauge .gauge-val",
            ".crew-station-select", ".station-badge", ".market-trend-badge",
            ".target-info-grid", ".log-line .log-time", ".log-line .log-tag",
            ".fleet-upkeep-line", ".fleet-stance-label", ".fleet-stance-btn",
            ".fleet-stance-hint", ".fleet-role",
        )
        for selector in selectors:
            match = re.search(rf"^{re.escape(selector)}[^{{]*\{{[^}}]*font-size:\s*([\d.]+)px", self.css, re.M)
            self.assertIsNotNone(match, f"{selector} must declare a pixel font-size")
            self.assertGreaterEqual(float(match.group(1)), 12.0, f"{selector} is below the 12px floor")

    def test_ability_pip_contrast_meets_wcag_aa(self):
        # 0.7 alpha blends to >=4.7:1 on both pip backgrounds; lower alphas fail AA.
        for selector in (".cadet-pip", ".cadet-pip-divider"):
            block = re.search(rf"^{re.escape(selector)} \{{[^}}]*\}}", self.css, re.M)
            self.assertIsNotNone(block, f"{selector} must be declared")
            alpha = re.search(r"color: rgba\(127, 183, 201, ([\d.]+)\)", block.group(0))
            self.assertIsNotNone(alpha, f"{selector} must use the muted cyan token")
            self.assertGreaterEqual(float(alpha.group(1)), 0.7,
                                    f"{selector} contrast falls below WCAG AA")

    def test_ship_labels_and_portrait_initials_use_12px(self):
        self.assertNotIn('font-size="9"', self.js)
        self.assertIn('font-size="12"', self.js)
        self.assertIn("Math.max(12, size * 0.24)", self.js)

    def test_fleet_stance_buttons_meet_the_minimum_target_size(self):
        match = re.search(r"^\.fleet-stance-btn \{[^}]*min-height:\s*(\d+)px", self.css, re.M)
        self.assertIsNotNone(match, ".fleet-stance-btn must declare a min-height")
        self.assertGreaterEqual(int(match.group(1)), 24,
                                "fleet stance buttons are below the 24px target floor")


    def test_legacy_theme_tokens_alias_the_console_palette(self):
        self.assertIn("--neon-cyan: var(--console-cyan)", self.css)
        self.assertIn("--text-primary: var(--console-ivory)", self.css)

    def test_core_palette_is_declared_once(self):
        tokens = {
            "--console-bg": "#06090f",
            "--console-panel": "#0c121c",
            "--console-panel-2": "#101825",
            "--console-gold": "#c9a35a",
            "--console-gold-bright": "#e2c078",
            "--console-ivory": "#ece4d4",
            "--console-cyan": "#7fb7c9",
            "--console-red": "#c96b5a",
            "--console-green": "#8fbf9f",
            "--console-purple": "#a98bbd",
        }
        remainder = self.css
        for token, value in tokens.items():
            self.assertIn(f"{token}: {value};", self.css)
            remainder = remainder.replace(f"{token}: {value};", "")
        for token, value in tokens.items():
            self.assertEqual(remainder.lower().count(value), 0, f"{value} must use {token}")


class TestDrydockServiceQuotes(unittest.TestCase):
    """The service deck must quote the engine's live prices, not a client estimate."""

    @classmethod
    def setUpClass(cls):
        cls.js = APP_JS.read_text(encoding="utf-8")

    def test_service_labels_read_the_engine_quote(self):
        self.assertIn("const drydock = this.state.drydock", self.js)
        for label in ("repairCostLabel", "refuelCostLabel", "overhaulCostLabel"):
            self.assertIn(f"this.{label}", self.js)
        self.assertNotIn("Math.round(wearVal * 4.5)", self.js,
                         "overhaul cost must come from the engine, not a client estimate")


class TestRelicFusionCockpit(unittest.TestCase):
    """Relic fusion needs a cockpit path beside the CLI and REST endpoint."""

    @classmethod
    def setUpClass(cls):
        cls.js = APP_JS.read_text(encoding="utf-8")
        cls.css = STYLE_CSS.read_text(encoding="utf-8")

    def test_relic_panel_offers_fusion_controls(self):
        self.assertIn("btn-relic-fuse", self.js)
        self.assertIn("handleFuseRelics", self.js)
        self.assertIn("/api/relics/fuse", self.js)
        self.assertIn(".btn-relic-fuse", self.css)
        self.assertIn("FUSE 3×", self.js)


class TestParticleFX(unittest.TestCase):
    """Visual-only particle layer: pooled, frame-updated and wired to world actions."""


    @classmethod
    def setUpClass(cls):
        cls.html = INDEX_HTML.read_text(encoding="utf-8")
        cls.js = APP_JS.read_text(encoding="utf-8")
        path = STATIC_DIR / "particles.js"
        cls.particles = path.read_text(encoding="utf-8") if path.exists() else ""

    def test_particle_system_loads_before_the_cockpit(self):
        self.assertIn('src="particles.js"', self.html)
        self.assertLess(self.html.index('src="particles.js"'), self.html.index('src="app.js"'))
        self.assertIn("window.ParticleSystem = ParticleSystem", self.particles)

    def test_particle_pool_is_capped(self):
        self.assertIn("class ParticleSystem", self.particles)
        self.assertIn("this.max", self.particles)
        self.assertIn("this.items.length >= this.max", self.particles)

    def test_frame_updates_and_draws_the_layer(self):
        self.assertIn("this.particles?.update()", self.js)
        self.assertIn("this.particles?.draw(ctx)", self.js)
        self.assertIn("globalCompositeOperation", self.particles)
        self.assertIn("ctx.restore()", self.particles)

    def test_ship_transit_scan_and_combat_emit_particles(self):
        self.assertIn("particles?.trail", self.js)
        self.assertIn("particles?.warp", self.js)
        self.assertIn("particles?.ring", self.js)
        self.assertIn("particles?.burst", self.js)
        self.assertIn("lastShipPosition", self.js)


class TestCombatVisual(unittest.TestCase):
    """Tactical combat viewport: two hulls, a firing beam and impact particles."""

    @classmethod
    def setUpClass(cls):
        cls.html = INDEX_HTML.read_text(encoding="utf-8")
        cls.js = APP_JS.read_text(encoding="utf-8")
        cls.css = STYLE_CSS.read_text(encoding="utf-8")

    def test_combat_card_has_a_tactical_canvas(self):
        self.assertIn('id="combatVisual"', self.html)
        self.assertIn(".combat-visual", self.css)

    def test_combat_visual_draws_two_ships_and_fx(self):
        self.assertIn("drawCombatVisual()", self.js)
        self.assertIn("this.combatFx", self.js)
        self.assertIn("this.combatScene", self.js)

    def test_combat_action_arms_a_beam_or_burst(self):
        self.assertIn("combatBeamUntil", self.js)
        self.assertIn("combatFlash", self.js)

    def test_ship_and_enemy_variants_are_resolved_on_the_map(self):
        self.assertIn("shipVariant()", self.js)
        self.assertIn("enemyVariant()", self.js)
        self.assertIn("this.shipVariant()", self.js)
        self.assertIn("this.enemyVariant()", self.js)

    def test_combat_stance_and_ability_hint_are_not_tiny(self):
        self.assertNotIn("font-size: 0.48rem", self.css)
        self.assertNotRegex(
            self.css,
            r"\.combat-stance-line\s*\{[^}]*font-size:\s*11px",
            "the combat stance line must meet the 12px floor",
        )

    def test_combat_reports_shield_deflection_and_hull_damage_audio(self):
        self.assertIn("this.sound.playShieldDeflect();", self.js)
        self.assertIn("this.sound.playHullDamage();", self.js)
        self.assertNotIn("playBuzzer", self.js, "fabrication failures must use a real SoundController method")



class TestSurfaceTileMap(unittest.TestCase):
    """Seeded surface tiles: biome coverage, canvas wiring and site selection."""

    @classmethod
    def setUpClass(cls):
        cls.html = INDEX_HTML.read_text(encoding="utf-8")
        cls.js = APP_JS.read_text(encoding="utf-8")
        cls.css = STYLE_CSS.read_text(encoding="utf-8")
        path = STATIC_DIR / "surfacemap.js"
        cls.surface = path.read_text(encoding="utf-8") if path.exists() else ""

    def test_surface_renderer_loads_before_the_cockpit(self):
        self.assertIn('src="surfacemap.js"', self.html)
        self.assertLess(self.html.index('src="surfacemap.js"'), self.html.index('src="app.js"'))
        self.assertIn("window.SurfaceMapRenderer = SurfaceMapRenderer", self.surface)

    def test_biome_palettes_cover_landable_types(self):
        for body_type in (
            "terrestrial", "oceanic", "savanna", "tundra", "super_earth", "desert_world",
            "barren", "ice_world", "lava_world", "volcanic", "toxic", "gas_giant",
        ):
            self.assertTrue(body_type in self.surface, f"no surface biome for {body_type}")

    def test_surface_card_embeds_the_map_canvas(self):
        self.assertIn('id="surfaceMapCanvas"', self.js)
        self.assertIn(".surface-map-canvas", self.css)
        self.assertIn("this.surfaceMap.draw(", self.js)

    def test_clicking_a_site_selects_the_operation(self):
        self.assertIn("hitTest", self.surface)
        self.assertIn("surfaceSelectedOp", self.js)
        self.assertIn("this.surfaceMap.hitTest(", self.js)

    def test_map_is_seeded_by_body_and_operations(self):
        self.assertIn("generate(body, operations)", self.surface)
        self.assertIn("body.id", self.surface)
        self.assertIn("list.map", self.surface)


class TestStrategyPanels(unittest.TestCase):
    """Strategy actions in the cockpit: war pledges, outpost founding and the monthly treasury."""

    @classmethod
    def setUpClass(cls):
        parser = _TreeBuilder()
        parser.feed(INDEX_HTML.read_text(encoding="utf-8"))
        parser.close()
        cls.dom = parser.root
        cls.js = APP_JS.read_text(encoding="utf-8")
        cls.css = STYLE_CSS.read_text(encoding="utf-8")

    def test_wars_panel_sits_in_the_factions_tab_and_pledges(self):
        self.assertIsNotNone(self.dom.find_by_id("tabContentFactions").find_by_id("warsList"))
        self.assertIn('"/api/war/support"', self.js)

    def test_only_your_own_wars_offer_a_ceasefire_petition(self):
        self.assertIn('data-petition-ceasefire', self.js)
        self.assertIn("PETITION CEASEFIRE", self.js)
        self.assertIn("Sovereign war", self.js, "third-party wars are not the captain's to end")
        self.assertNotIn('"/api/war/mediate"', self.js)
        self.assertRegex(self.css, r"\.war-mediate\s*\{[^}]*display:\s*flex")

    def test_open_space_anchor_draws_the_flagship_and_prices_from_the_anchor(self):
        self.assertIn("VF-FLAGSHIP (OPEN SPACE)", self.js)
        self.assertIn("ship.waypoint_au", self.js)
        self.assertIn("ship.waypoint_angle", self.js)

    def test_third_party_wars_never_expose_a_player_peace_button(self):
        self.assertNotIn("MEDIATE CEASEFIRE", self.js)
        self.assertNotIn("mediate_war", self.js)

    def test_outposts_are_founded_from_the_empire_tab(self):
        self.assertIsNotNone(self.dom.find_by_id("tabContentEmpire").find_by_id("outpostBuild"))
        self.assertIn('"/api/outpost/build"', self.js)
        self.assertNotIn("use the outpost build API/CLI", self.js)

    def test_treasury_is_reported_per_month(self):
        self.assertIn("net_per_month", self.js)
        self.assertNotIn("net_per_tick", self.js)


class TestPostPushPolishLayout(unittest.TestCase):
    """Contract header readability, compact reactor strip and deterministic surface scenario."""

    @classmethod
    def setUpClass(cls):
        cls.css = STYLE_CSS.read_text(encoding="utf-8")
        cls.js = APP_JS.read_text(encoding="utf-8")
        cls.html = INDEX_HTML.read_text(encoding="utf-8")
        cls.browser_tool = (STATIC_DIR.parent.parent / "tools" / "ui_browser.py").read_text(encoding="utf-8")

    def test_decision_overlay_sits_above_the_main_menu(self):
        decision = re.search(r"\.decision-overlay\s*\{[^}]*z-index:\s*(\d+)", self.css, re.S)
        menu = re.search(r"\.main-menu-overlay\s*\{[^}]*z-index:\s*(\d+)", self.css, re.S)
        self.assertIsNotNone(decision)
        self.assertIsNotNone(menu)
        self.assertGreater(int(decision.group(1)), int(menu.group(1)))

    def test_target_card_scrolls_instead_of_spilling_at_short_viewports(self):
        self.assertRegex(self.css, r"\.nav-target-card\s*\{[^}]*overflow-y:\s*auto", re.S)
        self.assertRegex(self.css, r"\.nav-target-card\s*\{[^}]*overscroll-behavior:\s*contain", re.S)

    def test_target_card_reports_population_capacity_and_world_tech(self):
        self.assertIn('id="targetCapacity"', self.html)
        self.assertIn('id="targetTech"', self.html)
        self.assertIn("population_capacity", self.js)
        self.assertIn("DYSON SWARM", self.js)

    def test_contract_header_stacks_short_badge_above_unclamped_title_at_narrow_widths(self):
        self.assertIn("contract-cat-label-full", self.js)
        self.assertIn("contract-cat-label-short", self.js)
        self.assertRegex(
            self.css,
            r"\.contract-card\s*>\s*\.contract-header\s*\{\s*flex-direction:\s*column",
        )

    def test_compact_reactor_strip_uses_four_proportional_tracks(self):
        self.assertIn("grid-template-columns: 1.12fr 1.12fr 1.22fr 0.82fr;", self.css)
        self.assertIn(".hud-command-strip .pwr-icon { display: none; }", self.css)

    def test_surface_ops_scrolls_target_card_and_browser_driver_prepares_surface(self):
        self.assertIn('this.surfaceOps.closest(".nav-target-card")', self.js)
        self.assertIn(".surface-op-main .surface-op-reward { order: 2; margin-left: auto; white-space: nowrap; }", self.css)
        self.assertIn(".hud-command-strip .skill-quick-icon { display: none; }", self.css)
        self.assertIn('"surface"', self.browser_tool)
        self.assertIn("def _prepare_surface(", self.browser_tool)
        self.assertIn("engine.allow_decision_events = False", self.browser_tool)

    def test_waypoint_review_prepares_an_open_space_anchor(self):
        self.assertIn('"waypoint"', self.browser_tool)
        self.assertIn("def _prepare_waypoint(", self.browser_tool)
        self.assertIn('args.scenario == "waypoint"', self.browser_tool)
        self.assertIn("waypoint_au", self.browser_tool)

    def test_factions_review_prepares_a_coalition_war_for_the_petition_control(self):
        self.assertIn("def _prepare_factions(", self.browser_tool)
        self.assertIn('if args.tab == "factions"', self.browser_tool)
        self.assertIn("_prepare_factions(engine)", self.browser_tool)
        self.assertIn('"sol_coalition" in (war.attacker_id, war.defender_id)', self.browser_tool)

    def test_every_click_has_a_stable_handle_for_automation(self):
        self.assertIn("voidfarerClickMap", self.js)
        self.assertIn("clickMap()", self.js)
        self.assertIn("ensureTestId", self.js)
        self.assertIn("voidfarerAgentActions", self.js)
        self.assertIn("/api/agent/actions", self.js)

    def test_aikit_link_and_decision_cadence_are_visible(self):
        self.assertIn('data-testid="aikit-link"', self.html)
        self.assertIn('data-testid="setting-decision-cadence"', self.html)
        self.assertIn('"/api/settings/decisions"', self.js)
        self.assertIn('<option value="relaxed" selected>', self.html,
                      "the settings form must default to the relaxed cadence")

    def test_repeated_row_controls_get_unique_testids(self):
        self.assertIn("element.dataset[identity[0]]}-${index}", self.js)
        self.assertIn("market BUY/SELL", self.js)

    def test_galaxy_traffic_is_selectable_and_target_card_state_is_reset(self):
        self.assertGreaterEqual(self.js.count("galaxyTrafficPositions("), 3)
        self.assertIn('classList.remove("is-devastated")', self.js)
        self.assertIn("this.transitPreviewBodyId = null;", self.js)

    def test_browser_review_proves_every_click_has_a_unique_handle(self):
        self.assertIn("def _click_probe(", self.browser_tool)
        self.assertIn("window.voidfarerClickMap", self.browser_tool)
        self.assertIn("--click-map", self.browser_tool)
        self.assertIn("missing_testid", self.browser_tool)
        self.assertIn("duplicates", self.browser_tool)

    def test_every_static_button_can_be_identified_by_a_headless_driver(self):
        class _Buttons(HTMLParser):
            def __init__(self):
                super().__init__()
                self.unidentified = []

            def handle_starttag(self, tag, attrs):
                if tag != "button":
                    return
                data = dict(attrs)
                hooks = ("id", "data-testid", "data-slot", "data-lot", "data-type", "data-mode", "data-action")
                if not any(data.get(hook) for hook in hooks):
                    self.unidentified.append(data)

        parser = _Buttons()
        parser.feed(self.html)
        self.assertEqual(parser.unidentified, [], "every button needs an id, testid or data hook")

    def test_event_toasts_clear_the_left_terminal_at_720p(self):
        self.assertRegex(
            self.css,
            r"@media\s*\(max-width:\s*1599px\)\s*\{[^@]*\.event-popup-container\s*\{"
            r"[^}]*left:\s*auto[^}]*right:\s*448px[^}]*width:\s*min\(360px,\s*28vw\)",
            re.S,
        )

    def test_scroll_cue_text_meets_the_twelve_pixel_floor(self):
        self.assertRegex(
            self.css,
            r"\.deck-scroll-cue\s*\{[^}]*font-size:\s*12px",
            re.S,
        )

    def test_compact_command_strip_controls_meet_the_24px_target(self):
        self.assertIn(
            ".hud-command-strip .reactor-mode-btn,\n"
            "    .hud-command-strip #btnVentReactor { min-height: 24px; }",
            self.css,
        )
        self.assertIn(
            ".hud-command-strip .skill-quick-chip { min-height: 24px; padding: 1px 5px; }",
            self.css,
        )


class TestTerminalDeckScrolling(unittest.TestCase):
    """Long terminal tabs must scroll inside the deck instead of running off-screen."""

    @classmethod
    def setUpClass(cls):
        cls.css = STYLE_CSS.read_text(encoding="utf-8")
        cls.js = APP_JS.read_text(encoding="utf-8")
        cls.html = INDEX_HTML.read_text(encoding="utf-8")

    def test_active_tab_content_scrolls_within_the_left_deck(self):
        self.assertRegex(
            self.css,
            r"\.panel-left\s*>\s*\.terminal-content-stack\s*\{[^}]*overflow-y:\s*auto",
            re.S,
        )
        self.assertRegex(
            self.css,
            r"\.panel-left\s*>\s*\.terminal-content-stack\s*\{[^}]*overscroll-behavior:\s*contain",
            re.S,
        )

    def test_left_deck_stretches_its_rows_so_the_scroll_area_has_a_height(self):
        self.assertRegex(
            self.css,
            r"\.panel-left\s*\{[^}]*align-items:\s*stretch",
            re.S,
        )

    def test_faction_list_fills_the_deck_instead_of_a_pixel_cap(self):
        self.assertRegex(
            self.css,
            r"\.factions-panel\s*\{[^}]*max-height:\s*100%",
            re.S,
        )
        self.assertNotRegex(self.css, r"\.factions-panel\s*\{[^}]*max-height:\s*520px")

    def test_dyson_shell_replaces_the_star_corona(self):
        self.assertIn("hasDysonSwarm", self.js)
        self.assertIn('if (b.body_type === "star" && hasDysonSwarm)', self.js)
        self.assertIn('b.body_type === "dyson_sphere" ? cx', self.js)

    def test_more_below_cue_is_a_real_element_not_the_decorative_frame(self):
        self.assertIn('id="deckScrollCue"', self.html)
        self.assertIn("deck-scroll-cue", self.css)
        self.assertIn(".panel-left.has-more-below .deck-scroll-cue", self.css)
        self.assertIn("initDeckScrollHint", self.js)
        self.assertIn('classList.toggle("has-more-below"', self.js)

    def test_cue_also_watches_inner_tab_scrollers(self):
        self.assertIn('stack.addEventListener("scroll", sync, true)', self.js)
        self.assertIn('querySelectorAll(".tab-content")', self.js)

    def test_outliner_panel_ends_with_its_sections(self):
        rules = re.findall(r"\.panel-left\s*\{([^}]*)\}", self.css, re.S)
        self.assertTrue(rules, "missing .panel-left rule")
        final_rule = rules[-1]
        self.assertIn("align-self: start", final_rule,
                      "the left drawer must not stretch to the bottom of its grid area")
        self.assertIn("height: fit-content", final_rule,
                      "the left drawer must end with its content instead of filling the column")
        self.assertIn("max-height: 100%", final_rule,
                      "long tab content must still scroll inside the viewport")


class TestShipDisclosures(unittest.TestCase):
    """The dense SHIP tab defaults to collapsed rooms and module catalog."""

    @classmethod
    def setUpClass(cls):
        cls.html = INDEX_HTML.read_text(encoding="utf-8")
        cls.js = APP_JS.read_text(encoding="utf-8")
        cls.css = STYLE_CSS.read_text(encoding="utf-8")

    def test_rooms_and_catalog_use_named_disclosures(self):
        self.assertIn('id="btnToggleShipRooms"', self.html)
        self.assertIn('data-label="ROOMS"', self.html)
        self.assertIn('id="shipRoomDetails" hidden', self.html)
        self.assertIn('id="btnToggleShipCatalog"', self.html)
        self.assertIn('data-label="MODULES"', self.html)
        self.assertIn('id="shipModulesGrid" hidden', self.html)
        self.assertIn("is-collapsed", self.html)
        self.assertIn("toggleShipDisclosure", self.js)
        self.assertIn("applyDisclosure", self.js)
        self.assertIn(".ship-room-details[hidden], .ship-modules-grid[hidden]", self.css)


class TestHudLabelPolish(unittest.TestCase):
    """The radar scale label and the Battle Focus chip must not clip."""

    @classmethod
    def setUpClass(cls):
        cls.js = APP_JS.read_text(encoding="utf-8")

    def test_range_scale_label_stays_right_of_the_drawer(self):
        self.assertIn("const scaleLabelX = Math.max(", self.js)
        self.assertIn("padX + ctx.measureText(scaleLabel).width / 2", self.js)
        self.assertIn("padX + scalePx * 0.5", self.js)

    def test_battle_focus_chip_uses_the_short_focus_label(self):
        self.assertIn('name: "Battle Focus", label: "Focus"', self.js)
        self.assertNotIn('label: "Battle Focus"', self.js)


class TestReactorFineTune(unittest.TestCase):
    """The reactor doctrine presets stay visible; manual sliders are optional."""

    @classmethod
    def setUpClass(cls):
        cls.html = INDEX_HTML.read_text(encoding="utf-8")
        cls.js = APP_JS.read_text(encoding="utf-8")
        cls.css = STYLE_CSS.read_text(encoding="utf-8")

    def test_manual_sliders_default_to_hidden(self):
        self.assertIn('id="btnTogglePowerDetails"', self.html)
        self.assertIn('data-label="FINE TUNE"', self.html)
        self.assertIn('id="powerDetails" hidden', self.html)
        self.assertLess(
            self.html.index('id="powerDetails"'),
            self.html.index('id="sliderEng"'),
        )
        self.assertLess(
            self.html.index('id="reactorModeRow"'),
            self.html.index('id="powerDetails"'),
        )
        self.assertIn("#powerDetails[hidden]", self.css)
        self.assertIn(".power-fine-tune-btn", self.css)
        self.assertIn("btnTogglePowerDetails", self.js)
        self.assertIn("toggleSectionDisclosure", self.js)

    def test_power_hint_names_the_visible_presets(self):
        story_py = (STATIC_DIR.parent / "story.py").read_text(encoding="utf-8")
        self.assertIn("click ECONOMY or OVERDRIVE in the reactor strip", story_py)
        self.assertNotIn("adjust the reactor sliders", story_py)


class TestQuestsCondensation(unittest.TestCase):
    """QUESTS keeps heads-up counts and claimable rewards before the logs."""

    @classmethod
    def setUpClass(cls):
        cls.html = INDEX_HTML.read_text(encoding="utf-8")
        cls.js = APP_JS.read_text(encoding="utf-8")
        cls.css = STYLE_CSS.read_text(encoding="utf-8")

    def test_claimables_and_counts_precede_hidden_logs(self):
        self.assertIn('id="questsSummary"', self.html)
        self.assertIn('id="questsClaimable"', self.html)
        self.assertIn('id="questsClaimCount"', self.html)
        self.assertLess(
            self.html.index('id="questsClaimable"'),
            self.html.index('id="activeQuestsDetails"'),
        )
        self.assertIn('id="activeQuestsDetails" hidden', self.html)
        self.assertIn('id="completedQuestsDetails" hidden', self.html)
        self.assertIn('id="btnToggleActiveQuests"', self.html)
        self.assertIn('id="btnToggleCompletedQuests"', self.html)
        self.assertIn("#activeQuestsDetails[hidden]", self.css)
        self.assertIn("#completedQuestsDetails[hidden]", self.css)

    def test_summary_and_claim_cards_are_rendered(self):
        self.assertIn("this.questsSummary.innerHTML", self.js)
        self.assertIn("this.questsClaimable.innerHTML", self.js)
        self.assertIn("this.questsClaimCount.textContent", self.js)
        self.assertIn("syncQuestDisclosureLabels", self.js)
        self.assertIn('"ACTIVE QUESTS", activeCount', self.js)
        self.assertIn('"COMPLETED QUESTS", completedCount', self.js)
        self.assertIn("quest-claim-card", self.js)
        self.assertIn("data-claim-quest", self.js)
        self.assertIn(".quest-claim-card", self.css)
        self.assertIn(".quest-claim-empty", self.css)


class TestAICaptainsCondensation(unittest.TestCase):
    """AI CAPTAINS keeps the count strip and headline rows before full dossiers."""

    @classmethod
    def setUpClass(cls):
        cls.html = INDEX_HTML.read_text(encoding="utf-8")
        cls.js = APP_JS.read_text(encoding="utf-8")
        cls.css = STYLE_CSS.read_text(encoding="utf-8")

    def test_headlines_and_counts_precede_hidden_dossiers(self):
        self.assertIn('id="aiSummary"', self.html)
        self.assertIn('id="aiCount"', self.html)
        self.assertIn('id="btnToggleAI"', self.html)
        self.assertIn('data-label="CAPTAIN DOSSIERS"', self.html)
        self.assertLess(
            self.html.index('id="aiSummary"'),
            self.html.index('id="aiDetails"'),
        )
        self.assertIn('id="aiDetails" hidden', self.html)
        self.assertIn("#aiDetails[hidden]", self.css)

    def test_count_and_headline_rows_are_rendered(self):
        self.assertIn("this.aiSummary.innerHTML", self.js)
        self.assertIn("this.aiCount.textContent", self.js)
        self.assertIn("syncAIDisclosureLabel", self.js)
        self.assertIn("CAPTAIN DOSSIERS", self.js)
        self.assertIn("ai-summary-row", self.js)
        self.assertIn("TRUST ${trust}", self.js)
        self.assertIn(".ai-summary-row", self.css)


class TestMessagesCondensation(unittest.TestCase):
    """MESSAGES keeps the inbox counts and headline rows before the archive."""

    @classmethod
    def setUpClass(cls):
        cls.html = INDEX_HTML.read_text(encoding="utf-8")
        cls.js = APP_JS.read_text(encoding="utf-8")
        cls.css = STYLE_CSS.read_text(encoding="utf-8")

    def test_headlines_and_counts_precede_hidden_archive(self):
        self.assertIn('id="messagesSummary"', self.html)
        self.assertIn('id="messagesCount"', self.html)
        self.assertIn('id="btnToggleMessages"', self.html)
        self.assertIn('data-label="MESSAGE ARCHIVE"', self.html)
        self.assertLess(
            self.html.index('id="messagesSummary"'),
            self.html.index('id="messagesDetails"'),
        )
        self.assertIn('id="messagesDetails" hidden', self.html)
        self.assertIn("#messagesDetails[hidden]", self.css)

    def test_count_and_headline_rows_are_rendered(self):
        self.assertIn("this.messagesSummary.innerHTML", self.js)
        self.assertIn("this.messagesCount.textContent", self.js)
        self.assertIn("syncMessagesDisclosureLabel", self.js)
        self.assertIn("MESSAGE ARCHIVE", self.js)
        self.assertIn("messages-summary-row", self.js)
        self.assertIn("RESOLVED", self.js)
        self.assertIn(".messages-summary-row", self.css)
        self.assertIn(".messages-summary-row.unread", self.css)


class TestHeaderBadgeLegibility(unittest.TestCase):
    """Terminal header badges meet the 12px readability floor."""

    @classmethod
    def setUpClass(cls):
        cls.css = STYLE_CSS.read_text(encoding="utf-8")

    def test_header_badges_use_twelve_pixel_text(self):
        rule = self.css.split(".tab-content > .panel-header > button,")[1].split("}", 1)[0]
        self.assertIn(".tab-content > .panel-header > .badge-arch", rule)
        self.assertIn("font-size: 12px;", rule)
        self.assertNotIn("font-size: 11px;", rule)


class TestFleetDockedLegibility(unittest.TestCase):
    """FLEET keeps docked drone and escort text readable at 1280px."""

    @classmethod
    def setUpClass(cls):
        cls.css = STYLE_CSS.read_text(encoding="utf-8")

    def test_drone_card_stacks_its_identity_and_stats(self):
        anchor = "#fleetRoster .drone-card {"
        self.assertIn(anchor, self.css)
        block = self.css.split(anchor, 1)[1].split("}", 1)[0]
        self.assertIn("grid-template-columns: 24px minmax(0, 1fr);", block)
        self.assertIn("grid-template-rows: auto auto auto auto auto;", block)
        self.assertIn("#fleetRoster .drone-card .drone-stats {", self.css)
        self.assertIn("#fleetRoster .drone-card .drone-actions {", self.css)

    def test_escort_shop_and_procurement_wrap_at_docked_width(self):
        self.assertIn("#escortShopGrid .fleet-procurement-row,", self.css)
        anchor = "#escortShopGrid .procurement-info strong,"
        self.assertIn(anchor, self.css)
        block = self.css.split(anchor, 1)[1].split("}", 1)[0]
        self.assertIn("white-space: normal;", block)
        self.assertIn("text-overflow: clip;", block)
        self.assertIn("#escortShopGrid .procurement-info small,", self.css)


class TestShipInteriorStatusLegibility(unittest.TestCase):
    """The SHIP interior status wraps instead of truncating at a 12em cap."""

    @classmethod
    def setUpClass(cls):
        cls.css = STYLE_CSS.read_text(encoding="utf-8")

    def test_status_wraps_without_a_hard_cap(self):
        rule = self.css.split(".ship-interior-status {", 1)[1].split("}", 1)[0]
        self.assertIn("white-space: normal;", rule)
        self.assertIn("overflow: visible;", rule)
        self.assertNotIn("max-width:", rule)
        self.assertNotIn("text-overflow: ellipsis;", rule)


class TestCrewCondensation(unittest.TestCase):
    """CREW keeps cash flow and officer headlines before full rosters."""

    @classmethod
    def setUpClass(cls):
        cls.html = INDEX_HTML.read_text(encoding="utf-8")
        cls.js = APP_JS.read_text(encoding="utf-8")
        cls.css = STYLE_CSS.read_text(encoding="utf-8")

    def test_roster_and_recruitment_default_to_disclosures(self):
        self.assertIn('id="crewSummary"', self.html)
        self.assertIn('id="crewCount"', self.html)
        self.assertIn('id="crewRosterDetails" hidden', self.html)
        self.assertLess(
            self.html.index('id="crewRosterDetails"'),
            self.html.index('id="crewRoster"'),
        )
        self.assertIn('id="btnToggleCrewRoster"', self.html)
        self.assertIn('id="crewAssignmentsDetails" hidden', self.html)
        self.assertLess(
            self.html.index('id="crewAssignmentsDetails"'),
            self.html.index('id="crewAssignments"'),
        )
        self.assertIn('id="btnToggleCrewAssignments"', self.html)
        self.assertIn("#crewRosterDetails[hidden]", self.css)
        self.assertIn("#crewAssignmentsDetails[hidden]", self.css)

    def test_headline_rows_and_counts_are_rendered(self):
        self.assertIn("this.crewSummary.innerHTML", self.js)
        self.assertIn("this.crewCount.textContent", self.js)
        self.assertIn("syncCrewDisclosureLabels", self.js)
        self.assertIn('"ROSTER", crewCount', self.js)
        self.assertIn('"RECRUIT & ROLES", roleCount', self.js)
        self.assertIn(".crew-summary-row", self.css)
        self.assertIn("this.btnToggleCrewRoster", self.js)
        self.assertIn("this.btnToggleCrewAssignments", self.js)

    def test_detailed_crew_and_role_rows_stack(self):
        crew_rule = self.css.split("#crewRoster .crew-row {", 1)[1].split("}", 1)[0]
        self.assertIn('"portrait info"', crew_rule)
        self.assertIn('"morale morale"', crew_rule)
        self.assertIn('"actions actions"', crew_rule)
        role_rule = self.css.split("#crewAssignments .crew-role-row {", 1)[1].split("}", 1)[0]
        self.assertIn('"info info"', role_rule)
        self.assertIn('"cost recruit"', role_rule)


class TestSkillsCondensation(unittest.TestCase):
    """SKILLS keeps six training rows and discloses perks and relics."""

    @classmethod
    def setUpClass(cls):
        cls.html = INDEX_HTML.read_text(encoding="utf-8")
        cls.js = APP_JS.read_text(encoding="utf-8")
        cls.css = STYLE_CSS.read_text(encoding="utf-8")

    def test_training_rows_stay_visible_and_catalogs_are_disclosed(self):
        self.assertIn('id="skillsGrid"', self.html)
        self.assertLess(
            self.html.index('id="skillsGrid"'),
            self.html.index('id="perksDetails"'),
        )
        self.assertIn('id="perksDetails" hidden', self.html)
        self.assertIn('id="relicsDetails" hidden', self.html)
        self.assertIn('id="btnTogglePerks"', self.html)
        self.assertIn('id="btnToggleRelics"', self.html)
        self.assertIn("#perksDetails[hidden]", self.css)
        self.assertIn("#relicsDetails[hidden]", self.css)

    def test_current_skill_rows_are_compact_and_trainable(self):
        self.assertIn('class="skill-row"', self.js)
        self.assertIn('data-train-skill=', self.js)
        self.assertIn("this.skillsTraining = true", self.js)
        self.assertIn("this.skillsTraining = false", self.js)
        self.assertIn("!this.skillsTraining && this.skillsGrid.contains", self.js)
        self.assertIn(".skill-row", self.css)
        self.assertIn("grid-template-areas:", self.css)

    def test_headlines_show_perk_and_relic_counts(self):
        self.assertIn('id="perksSummary"', self.html)
        self.assertIn('id="relicCount"', self.html)
        self.assertIn("this.perksSummary.textContent", self.js)
        self.assertIn("this.relicCount.textContent", self.js)
        self.assertIn('class="skills-system-grid"', self.html)
        self.assertIn(".skills-card-toggle", self.css)

    def test_narrow_perk_nodes_stack_instead_of_squeezing(self):
        rule = self.css.split(".skills-panel .perk-node { grid-template-columns: minmax(0, 1fr); }", 1)
        self.assertEqual(len(rule), 2, "missing narrow perk-node stack rule")
        tail = rule[1]
        self.assertIn("grid-row: 3", tail)
        self.assertIn("width: 100%", tail)


class TestEmpireCondensation(unittest.TestCase):
    """EMPIRE keeps research, outpost and faction headlines before catalogs."""

    @classmethod
    def setUpClass(cls):
        cls.html = INDEX_HTML.read_text(encoding="utf-8")
        cls.js = APP_JS.read_text(encoding="utf-8")
        cls.css = STYLE_CSS.read_text(encoding="utf-8")

    def test_catalogs_default_to_hidden_disclosures(self):
        cases = (
            ("researchDetails", "researchProjects", "btnToggleResearch", "RESEARCH"),
            ("outpostDetails", "outpostList", "btnToggleOutposts", "OUTPOSTS"),
            ("diplomacyDetails", "diplomacyList", "btnToggleDiplomacy", "FACTIONS"),
        )
        for details_id, list_id, button_id, label in cases:
            self.assertIn(f'id="{details_id}" hidden', self.html)
            self.assertLess(
                self.html.index(f'id="{details_id}"'),
                self.html.index(f'id="{list_id}"'),
                f"{list_id} must sit inside its hidden details",
            )
            self.assertIn(f'id="{button_id}"', self.html)
            self.assertIn(f'data-label="{label}"', self.html)
            self.assertIn(f"#{details_id}[hidden]", self.css)

    def test_headlines_carry_counts_and_summaries(self):
        for marker in ("researchCount", "outpostCount", "diplomacyCount", "diplomacySummary"):
            self.assertIn(f'id="{marker}"', self.html)
        self.assertIn("this.researchCount.textContent", self.js)
        self.assertIn("this.outpostCount.textContent", self.js)
        self.assertIn("this.diplomacyCount.textContent", self.js)
        self.assertIn("this.diplomacySummary.textContent", self.js)
        self.assertIn("alliedCount", self.js)
        self.assertIn("activeWars", self.js)
        self.assertIn("this.btnToggleResearch", self.js)
        self.assertIn("this.btnToggleOutposts", self.js)
        self.assertIn("this.btnToggleDiplomacy", self.js)
        self.assertIn("toggleSectionDisclosure", self.js)

    def test_diplomacy_rows_stack_instead_of_squeezing(self):
        self.assertIn(".empire-section-head", self.css)
        self.assertIn(".empire-summary", self.css)
        rule = self.css.split("#tabContentEmpire .diplomacy-row {", 1)[1].split("}", 1)[0]
        self.assertIn('"identity standing"', rule)
        self.assertIn('"actions actions"', rule)
        self.assertIn("#tabContentEmpire .diplomacy-actions", self.css)


class TestSurfaceOperationsCondensation(unittest.TestCase):
    """Surface work leads with a site strip and one selected operation."""

    @classmethod
    def setUpClass(cls):
        cls.js = APP_JS.read_text(encoding="utf-8")
        cls.css = STYLE_CSS.read_text(encoding="utf-8")

    def test_default_view_is_a_site_strip_and_selected_operation(self):
        self.assertIn("surface-site-strip", self.js)
        self.assertIn("surface-selected-op", self.js)
        self.assertIn("data-surface-select=", self.js)
        self.assertIn("data-surface-toggle=", self.js)
        self.assertIn("surfaceRewardItems(op)", self.js)
        self.assertIn("surfaceRiskClass(risk)", self.js)
        self.assertIn("RUN ABOVE", self.js)
        self.assertIn("this.surfaceMapOpen", self.js)
        self.assertIn("this.surfaceAllOpen", self.js)
        self.assertIn("this.surfaceSignature", self.js)

    def test_map_and_full_catalog_default_to_hidden(self):
        self.assertIn('id="surfaceMapDetails" ${this.surfaceMapOpen ? "" : "hidden"}', self.js)
        self.assertIn('id="surfaceAllDetails" ${this.surfaceAllOpen ? "" : "hidden"}', self.js)
        self.assertIn('>${mapMarkup}</div>', self.js)
        self.assertLess(
            self.js.index('id="surfaceAllDetails"'),
            self.js.index('class="surface-op-list"'),
        )
        self.assertIn('this.surfaceMapOpen ? "HIDE" : "SHOW"', self.js)
        self.assertIn('this.surfaceAllOpen ? "HIDE" : "SHOW"', self.js)

    def test_disclosure_css_and_description_clamp(self):
        self.assertIn(".surface-site-strip", self.css)
        self.assertIn(".surface-selected-op", self.css)
        self.assertIn(".surface-disclosure-toggle", self.css)
        self.assertIn("#surfaceMapDetails[hidden]", self.css)
        self.assertIn("#surfaceAllDetails[hidden]", self.css)
        selected_rule = self.css.split(".surface-selected-desc", 1)[1].split("}", 1)[0]
        self.assertIn("-webkit-line-clamp: 2", selected_rule)
        self.assertIn("overflow: hidden", selected_rule)


class TestTargetDossierCondensation(unittest.TestCase):
    """The radar dossier leads with identity, key stats and primary actions."""

    @classmethod
    def setUpClass(cls):
        cls.html = INDEX_HTML.read_text(encoding="utf-8")
        cls.js = APP_JS.read_text(encoding="utf-8")
        cls.css = STYLE_CSS.read_text(encoding="utf-8")

    def test_full_stat_grid_and_panels_sit_behind_details(self):
        details = self.html.index('id="targetDetails"')
        for marker in (
            'id="targetInfoGrid"',
            'id="targetResources"',
            'id="salvageInfo"',
            'id="transitPlan"',
        ):
            self.assertGreater(self.html.index(marker), details)
        self.assertIn('id="targetDetails" hidden', self.html)
        self.assertIn('id="btnToggleTargetDetails"', self.html)
        self.assertIn('data-label="DETAILS"', self.html)
        self.assertIn("#targetDetails[hidden]", self.css)

    def test_primary_actions_precede_details_and_secondary_actions_wait(self):
        actions = self.html.index('id="targetActions"')
        details = self.html.index('id="targetDetails"')
        more = self.html.index('id="targetMoreActions"')
        self.assertLess(actions, details)
        self.assertLess(actions, more)
        for primary in ("btnOrbitTarget", "btnQuantumTarget", "btnLandTarget",
                        "btnSalvageTarget", "btnJumpTarget", "btnHailTarget", "btnClearTarget"):
            self.assertLess(self.html.index(f'id="{primary}"'), details)
        for situational in ("btnScoopFuel", "btnRebuildTarget", "btnReliefTarget", "btnRestoreTarget"):
            self.assertGreater(self.html.index(f'id="{situational}"'), more)
        self.assertIn('id="targetMoreActions" hidden', self.html)
        self.assertIn('id="btnToggleTargetActions"', self.html)
        self.assertIn("#targetMoreActions[hidden]", self.css)

    def test_summary_and_disclosure_logic_is_wired(self):
        self.assertIn('id="targetSummary"', self.html)
        self.assertIn("setTargetSummary(items)", self.js)
        self.assertIn("syncTargetActionDisclosure()", self.js)
        self.assertIn("this.setTargetSummary([", self.js)
        self.assertGreaterEqual(self.js.count("this.setTargetSummary(["), 4)
        self.assertIn("btnToggleTargetDetails", self.js)
        self.assertIn("btnToggleTargetActions", self.js)
        self.assertIn("toggleSectionDisclosure", self.js)
        self.assertIn(".target-summary-strip", self.css)
        self.assertIn(".target-disclosure-toggle[hidden]", self.css)
        self.assertIn("-webkit-line-clamp: 2", self.css.split(".nav-target-card .target-desc", 1)[1])
        self.assertIn("this.targetDesc.title = this.targetDesc.textContent.trim()", self.js)


class TestLockedAbilityDisclosure(unittest.TestCase):
    """The strip shows unlocked powers first and hides locked chips by default."""

    @classmethod
    def setUpClass(cls):
        cls.html = INDEX_HTML.read_text(encoding="utf-8")
        cls.js = APP_JS.read_text(encoding="utf-8")
        cls.css = STYLE_CSS.read_text(encoding="utf-8")

    def test_locked_chips_default_to_hidden(self):
        self.assertIn('id="btnToggleLockedAbilities"', self.html)
        self.assertIn('id="lockedAbilitiesDetails" hidden', self.html)
        self.assertIn('id="hudLockedSkillsGrid"', self.html)
        self.assertIn("#lockedAbilitiesDetails[hidden]", self.css)
        self.assertIn(".skills-locked-toggle", self.css)

    def test_render_splits_unlocked_and_locked_abilities(self):
        self.assertIn("const unlockedIds = ABILITY_ORDER.filter", self.js)
        self.assertIn("const lockedIds = ABILITY_ORDER.filter", self.js)
        self.assertIn("this.hudLockedSkillsGrid.innerHTML", self.js)
        self.assertIn("SHOW LOCKED ${lockedCount}", self.js)
        self.assertIn("HIDE LOCKED ${lockedCount}", self.js)
        self.assertIn("this.lockedAbilitiesOpen", self.js)


class TestCombatTacticsDisclosure(unittest.TestCase):
    """Only four core combat actions stay visible; the rest are disclosed."""

    @classmethod
    def setUpClass(cls):
        cls.html = INDEX_HTML.read_text(encoding="utf-8")
        cls.js = APP_JS.read_text(encoding="utf-8")
        cls.css = STYLE_CSS.read_text(encoding="utf-8")

    def test_core_actions_stay_visible_and_secondary_actions_are_hidden(self):
        self.assertIn('id="btnToggleCombatTactics"', self.html)
        self.assertIn('data-label="TACTICS"', self.html)
        self.assertIn('id="combatTacticsDetails" hidden', self.html)
        for core in ("btnCombatFire", "btnCombatAbsorb", "btnCombatEvade", "btnCombatFlee"):
            self.assertLess(
                self.html.index(f'id="{core}"'),
                self.html.index('id="combatTacticsDetails"'),
            )
        for secondary in ("btnCombatDrone", "btnCombatPdc", "btnCombatBoard", "btnCombatGambit",
                          "btnSubsystemWeapons", "btnSubsystemShields", "btnSubsystemEngines",
                          "btnSubsystemBridge"):
            self.assertGreater(
                self.html.index(f'id="{secondary}"'),
                self.html.index('id="combatTacticsDetails"'),
            )
        self.assertNotIn('id="btnCombatTarget"', self.html)
        self.assertNotIn("btnCombatTarget", self.js)

    def test_disclosure_css_and_binding_exist(self):
        self.assertIn("#combatTacticsDetails[hidden]", self.css)
        self.assertIn(".combat-more-btn", self.css)
        self.assertIn("btnToggleCombatTactics", self.js)
        self.assertIn("this.combatTacticsDetails", self.js)
        self.assertIn("toggleSectionDisclosure", self.js)


class TestAdvancedLeftCondensation(unittest.TestCase):
    """The three largest advanced tabs start with summary-first disclosures."""

    @classmethod
    def setUpClass(cls):
        cls.html = INDEX_HTML.read_text(encoding="utf-8")
        cls.js = APP_JS.read_text(encoding="utf-8")
        cls.css = STYLE_CSS.read_text(encoding="utf-8")

    def test_large_catalogs_default_to_hidden_details(self):
        cases = (
            ("arsenalUpgradeDetails", "arsenalList"),
            ("chassisDetails", "shipyardChassisList"),
            ("ordnanceDetails", "weaponsBayList"),
            ("factionDetails", "factionsGrid"),
            ("corpDetails", "corpsGrid"),
            ("codexMilestoneDetails", "codexEntryList"),
        )
        for details_id, list_id in cases:
            self.assertIn(f'id="{details_id}" hidden', self.html)
            self.assertLess(
                self.html.index(f'id="{details_id}"'),
                self.html.index(f'id="{list_id}"'),
                f"{list_id} must sit inside its hidden details",
            )
            self.assertIn(f"#{details_id}[hidden]", self.css)

    def test_disclosure_buttons_and_counts_exist(self):
        pairs = (
            ("btnToggleArsenalUpgrades", "arsenalUpgradeCount", "UPGRADES"),
            ("btnToggleChassis", "chassisCount", "CHASSIS"),
            ("btnToggleOrdnance", "weaponsCount", "WEAPONS"),
            ("btnToggleFactionDossiers", "factionsCount", "FACTIONS"),
            ("btnToggleCorpDossiers", "corpsCount", "CORPORATIONS"),
            ("btnToggleCodexMilestones", "codexMilestoneCount", "SHOWN"),
        )
        for button_id, count_id, word in pairs:
            self.assertIn(f'id="{button_id}"', self.html)
            self.assertIn(f'id="{count_id}"', self.html)
            self.assertIn(word, self.js)
        self.assertIn("toggleSectionDisclosure", self.js)
        self.assertIn("sectionDisclosures", self.js)

    def test_small_card_lists_share_a_rhythm(self):
        self.assertIn(".quest-card { min-height: 96px; }", self.css)
        self.assertIn(".ai-list .ai-card { min-height: 200px; }", self.css)
        self.assertIn(".message-list .message-card { min-height: 168px; }", self.css)
        self.assertIn(".message-choice-btn span {", self.css)
        self.assertIn("-webkit-line-clamp: 2", self.css)

    def test_codex_filters_live_inside_the_milestone_disclosure(self):
        self.assertLess(
            self.html.index('id="codexMilestoneDetails"'),
            self.html.index('id="codexCategoryFilters"'),
        )
        self.assertIn(".codex-summary-strip { grid-template-columns: repeat(2, minmax(0, 1fr)); }", self.css)


class TestLeftPanelUniformity(unittest.TestCase):
    """Every left tab shares one header height and one section rhythm."""

    @classmethod
    def setUpClass(cls):
        cls.html = INDEX_HTML.read_text(encoding="utf-8")
        cls.js = APP_JS.read_text(encoding="utf-8")
        cls.css = STYLE_CSS.read_text(encoding="utf-8")

    def test_every_tab_header_is_one_compact_block(self):
        headers = re.findall(r"\.tab-content > \.panel-header \{([^}]*)\}", self.css, re.S)
        self.assertTrue(any("min-height: 56px" in body for body in headers))
        self.assertTrue(any("flex-wrap: wrap" in body for body in headers))
        titles = re.findall(
            r"\.tab-content > \.panel-header > \.panel-title \{([^}]*)\}", self.css, re.S
        )
        self.assertTrue(any(
            "font-size: 13.5px" in body and "text-overflow: ellipsis" in body
            for body in titles
        ))
        self.assertIn("white-space: nowrap", self.css.split("#tabContentCrew .panel-title", 1)[1])

    def test_section_headings_share_one_style(self):
        rule = re.search(
            r"\.tab-content \.subpanel-title,\s*"
            r"\.tab-content \.commission-title,\s*"
            r"\.tab-content \.research-queue-header \{([^}]*)\}",
            self.css,
            re.S,
        )
        self.assertIsNotNone(rule, "missing shared left-panel section heading rule")
        body = rule.group(1)
        self.assertIn("font-size: 12px", body)
        self.assertIn("color: var(--console-gold)", body)
        self.assertIn("text-transform: uppercase", body)

    def test_narrow_lists_stack_instead_of_squeezing(self):
        self.assertIn("#depotList .depot-card", self.css)
        self.assertIn('"cost start queue"', self.css)
        self.assertIn(".factions-meter-bar { grid-template-columns: minmax(0, 1fr); gap: 4px; }", self.css)

    def test_story_title_drops_the_duplicated_act_prefix(self):
        self.assertIn("this.storyChapterTitle.textContent = curChap.title.toUpperCase();", self.js)
        self.assertNotIn("ACT ${story.active_act}: ${curChap.title.toUpperCase()}", self.js)
        self.assertIn("activeTitle.title = activeTitle.textContent.trim();", self.js)

    def test_factions_title_and_intros_are_compacted(self):
        self.assertIn("FACTIONS & CORPORATIONS", self.html)
        self.assertNotIn("GALACTIC FACTIONS & CORPORATIONS", self.html)
        self.assertEqual(self.html.count('class="panel-intro-text" title='), 3)


class TestFleetDisclosures(unittest.TestCase):
    """The dense FLEET tab defaults to collapsed contracts and procurement."""

    @classmethod
    def setUpClass(cls):
        cls.html = INDEX_HTML.read_text(encoding="utf-8")
        cls.js = APP_JS.read_text(encoding="utf-8")
        cls.css = STYLE_CSS.read_text(encoding="utf-8")

    def test_contracts_and_commission_use_named_disclosures(self):
        self.assertIn('id="btnToggleMercenaries"', self.html)
        self.assertIn('data-label="MERCENARY CONTRACTS"', self.html)
        self.assertIn('id="mercenaryDetails" hidden', self.html)
        self.assertIn('id="btnToggleCommission"', self.html)
        self.assertIn('data-label="COMMISSION"', self.html)
        self.assertIn('id="commissionDetails" hidden', self.html)
        self.assertIn("id=\"mercenaryCount\"", self.html)
        self.assertIn(".fleet-disclosure-toggle", self.css)
        self.assertIn("#mercenaryDetails[hidden], #commissionDetails[hidden]", self.css)
        self.assertIn("toggleFleetDisclosure", self.js)
        self.assertIn("applyDisclosure", self.js)

    def test_mercenary_contracts_render_without_owned_drones(self):
        body = self.js.split("    renderFleet() {", 1)[1].split("    renderContracts() {", 1)[0]
        # After the drone list is read, no early return may skip the mercenary
        # block: owning zero drones must not hide the hiring contracts.
        after_drones = body.split("const drones = this.state.ship.fleet_drones || [];", 1)[1]
        self.assertNotIn("return;", after_drones)
        self.assertIn("if (this.mercenaryRoster)", after_drones)
        self.assertIn("this.mercenaryCount.textContent", after_drones)
        self.assertIn("No fleet drones active. Use SHOW COMMISSION", after_drones)


class TestCommerceDisclosures(unittest.TestCase):
    """The dense COMMERCE tab defaults to collapsed broker and freight sections."""

    @classmethod
    def setUpClass(cls):
        cls.html = INDEX_HTML.read_text(encoding="utf-8")
        cls.js = APP_JS.read_text(encoding="utf-8")
        cls.css = STYLE_CSS.read_text(encoding="utf-8")

    def test_auto_trade_and_freight_use_named_disclosures(self):
        self.assertIn('id="btnToggleAutoTrade"', self.html)
        self.assertIn('data-label="AUTO-TRADE"', self.html)
        self.assertIn('id="autoTradeDetails" hidden', self.html)
        self.assertIn('id="btnToggleQuantumFreight"', self.html)
        self.assertIn('data-label="QUANTUM FREIGHT"', self.html)
        self.assertIn('id="quantumFreightDetails" hidden', self.html)
        self.assertIn(".trade-disclosure-toggle", self.css)
        self.assertIn("#autoTradeDetails[hidden], #quantumFreightDetails[hidden]", self.css)
        self.assertIn("toggleTradeDisclosure", self.js)
        self.assertIn("applyDisclosure", self.js)

    def test_market_table_stays_above_the_optional_broker_panels(self):
        table = self.html.index('class="commodity-table-container"')
        auto = self.html.index('id="tradeAutomationPanel"')
        quantum = self.html.index('id="quantumFreightShell"')
        self.assertLess(table, auto)
        self.assertLess(auto, quantum)


class TestStoryDisclosureTargets(unittest.TestCase):
    """STORY's disclosure toggles keep the 24px target floor at laptop widths (ADR-335)."""

    @classmethod
    def setUpClass(cls):
        cls.html = INDEX_HTML.read_text(encoding="utf-8")
        cls.css = STYLE_CSS.read_text(encoding="utf-8")

    def test_void_and_comms_toggles_share_the_sized_disclosure_rule(self):
        self.assertIn('class="section-disclosure-toggle" id="btnToggleVoid"', self.html)
        self.assertIn('class="section-disclosure-toggle" id="btnToggleTransmissions"', self.html)
        self.assertIn(".ship-disclosure-toggle, .trade-disclosure-toggle, .fleet-disclosure-toggle,\n"
                      ".section-disclosure-toggle {", self.css)
        block = self.css.split(".section-disclosure-toggle {", 1)[1].split("}", 1)[0]
        self.assertIn("min-height: 26px;", block)
        self.assertIn("padding: 3px 8px;", block)


class TestPlayerAbilityDedup(unittest.TestCase):
    """The PLAYER card points at the command strip instead of duplicating its controls."""

    @classmethod
    def setUpClass(cls):
        cls.js = APP_JS.read_text(encoding="utf-8")
        cls.css = STYLE_CSS.read_text(encoding="utf-8")

    def test_player_card_has_no_second_ability_use_set(self):
        self.assertIn("player-ability-hint", self.js)
        self.assertIn("Use the bottom command strip", self.js)
        self.assertNotIn("data-use-ability", self.js)
        self.assertIn(".player-ability-hint", self.css)


class TestFocusRail(unittest.TestCase):
    """The default terminal rail shows the five core systems plus one disclosure."""

    @classmethod
    def setUpClass(cls):
        cls.html = INDEX_HTML.read_text(encoding="utf-8")
        cls.js = APP_JS.read_text(encoding="utf-8")
        cls.css = STYLE_CSS.read_text(encoding="utf-8")

    def test_advanced_systems_are_disclosed_by_one_control(self):
        self.assertEqual(self.html.count('data-advanced="true"'), 11)
        self.assertIn('id="btnToggleAdvancedTabs"', self.html)
        self.assertIn('MORE SYSTEMS', self.html)
        self.assertIn(
            '.deck-tabs-header:not(.show-advanced) .deck-tab-btn[data-advanced="true"]',
            self.css,
        )
        self.assertIn("setAdvancedTabsVisible", self.js)
        self.assertIn("this.setAdvancedTabsVisible(!this.advancedTabsVisible)", self.js)
        self.assertIn('getAttribute("data-advanced") === "true"', self.js)


class TestProgressionTrackLabels(unittest.TestCase):
    """The PLAYER card must name Commander and Pilot Mastery as separate tracks."""

    @classmethod
    def setUpClass(cls):
        cls.js = APP_JS.read_text(encoding="utf-8")
        cls.css = STYLE_CSS.read_text(encoding="utf-8")

    def test_player_card_labels_both_tracks(self):
        self.assertIn("COMMANDER LVL ${ch.level || 1}", self.js)
        self.assertIn("PILOT MASTERY LVL ${masteryLevel}", self.js)
        self.assertIn("this.state.ship?.mastery", self.js)
        self.assertIn(".character-mastery-row", self.css)


class TestAudioLevelUpCue(unittest.TestCase):
    """A Pilot Mastery promotion must invoke the synthesized level-up cue once."""

    @classmethod
    def setUpClass(cls):
        cls.js = APP_JS.read_text(encoding="utf-8")

    def test_promotion_calls_the_level_up_cue(self):
        self.assertIn("this._lastMasteryLevel", self.js)
        self.assertIn("this.sound.playLevelUp()", self.js)
        self.assertIn("masteryLevel > this._lastMasteryLevel", self.js)


class TestAudioMuteControl(unittest.TestCase):
    """The top-bar mute must persist and silence the master gain immediately."""

    @classmethod
    def setUpClass(cls):
        cls.js = APP_JS.read_text(encoding="utf-8")

    def test_toggle_persists_and_mutes_the_master_gain(self):
        self.assertIn("setEnabled(on)", self.js)
        self.assertIn("this.setEnabled(!this.enabled)", self.js)
        self.assertIn("this.enabled ? this.volume : 0", self.js)
        self.assertRegex(
            self.js,
            r'audioToggleBtn\.addEventListener\("click",[\s\S]{0,700}this\.saveSettings\(\)',
        )


class TestRadarTrafficLabels(unittest.TestCase):
    """NPC names must share the body-label collision map, not paint over it."""

    @classmethod
    def setUpClass(cls):
        cls.js = APP_JS.read_text(encoding="utf-8")

    def test_traffic_labels_join_the_collision_map(self):
        self.assertIn("this.placeRadarLabel(\n                    ctx, captain.name", self.js)
        self.assertNotIn("ctx.fillText(captain.name", self.js)


class TestCombatGaugeHonesty(unittest.TestCase):
    """The DRIVES gauge must reflect the persisted engines-disable state, not a brace posture."""

    @classmethod
    def setUpClass(cls):
        cls.js = APP_JS.read_text(encoding="utf-8")

    def test_engines_gauge_reads_persistent_disable(self):
        self.assertIn("c.enemy_engines_disabled", self.js)
        self.assertNotIn("const isBraced = c.enemy_intent === \"brace\"", self.js)


class TestCadetRibbonAtMinimumViewport(unittest.TestCase):
    """The onboarding ribbon must keep its content height at 1280x720."""

    @classmethod
    def setUpClass(cls):
        cls.css = STYLE_CSS.read_text(encoding="utf-8")

    def test_cadet_banner_opts_out_of_flex_shrink(self):
        self.assertRegex(
            self.css,
            r"(?s)\.cadet-academy-banner\s*\{[^}]*flex-shrink:\s*0",
            "the cadet ribbon is a flex item and must not shrink below its badge at 720p",
        )


class TestFactionEconomyCard(unittest.TestCase):
    """The faction card must show where money comes from and where it goes."""

    @classmethod
    def setUpClass(cls):
        cls.css = STYLE_CSS.read_text(encoding="utf-8")
        cls.js = APP_JS.read_text(encoding="utf-8")
        cls.html = INDEX_HTML.read_text(encoding="utf-8")

    def test_card_lists_tax_trade_industry_and_upkeep(self):
        self.assertIn("econ-breakdown", self.js)
        self.assertIn("TAX ${signed(tax)}", self.js)
        self.assertIn("TRADE ${signed(trade)}", self.js)
        self.assertIn("IND ${signed(industry)}", self.js)
        self.assertIn("UPKEEP", self.js)

    def test_breakdown_wraps_between_figures_not_mid_value(self):
        self.assertRegex(
            self.css,
            r"\.faction-economy\.econ-breakdown\s*\{[^}]*flex-wrap:\s*wrap",
            re.S,
        )
        self.assertIn('<span>TAX', self.js)

    def test_card_shows_positive_net_in_green(self):
        self.assertIn("econ-net", self.js)
        self.assertIn('net >= 0 ? "is-pos" : "is-neg"', self.js)
        self.assertRegex(self.css, r"\.econ-net\.is-pos\s*\{[^}]*color:")

    def test_card_shows_trade_partners_and_tech_progress(self):
        self.assertIn("trade_partner_names", self.js)
        self.assertIn("trade_partners", self.js)
        self.assertIn("tech_progress", self.js)
        self.assertIn("TRADE ${partners}", self.js)

class TestVectorTravelCockpit(unittest.TestCase):
    """Open-space vectors need a visible reticle and the same transit animation as bodies."""

    @classmethod
    def setUpClass(cls):
        cls.js = APP_JS.read_text(encoding="utf-8")
        cls.css = STYLE_CSS.read_text(encoding="utf-8")

    def test_selected_vector_draws_a_reticle_and_course(self):
        self.assertIn("drawPointSelection(ctx, cx, cy, auScale, ship);", self.js)
        self.assertIn("drawPointSelection(ctx, cx, cy, auScale, ship) {", self.js)
        self.assertIn("VECTOR ", self.js)
        self.assertIn("this.selectedType === \"point\"", self.js)

    def test_point_travel_starts_the_transit_animation(self):
        self.assertIn("this.startTravelAnimation(fromId, null, activeTravel);", self.js)
        self.assertIn("isPoint", self.js)
        self.assertIn("activeTravel.waypoint_au", self.js)
        self.assertIn("activeTravel.waypoint_angle", self.js)

    def test_transit_animation_marks_the_destination_vector(self):
        self.assertIn("anim.isPoint", self.js)
        self.assertIn("DESTINATION VECTOR", self.js)

    def test_browser_review_can_select_a_vector(self):
        tool = (STATIC_DIR.parent.parent / "tools" / "ui_browser.py").read_text(encoding="utf-8")
        self.assertIn('"vector"', tool)
        self.assertIn('selectedType = "point"', tool)

class TestWorldReliefCockpit(unittest.TestCase):
    """The target card must expose post-war rebuilding and relief controls."""

    @classmethod
    def setUpClass(cls):
        cls.html = INDEX_HTML.read_text(encoding="utf-8")
        cls.js = APP_JS.read_text(encoding="utf-8")

    def test_target_card_holds_rebuild_and_relief_actions(self):
        for element_id in ("btnRebuildTarget", "btnReliefTarget"):
            self.assertIn(f'id="{element_id}"', self.html)
        for marker in ("handleReconstructAction", '"/api/reconstruct"', "btnRebuildTarget", "btnReliefTarget"):
            self.assertIn(marker, self.js)

    def test_reconstruction_controls_have_stable_testids(self):
        self.assertIn('data-testid="rebuild-target"', self.html)
        self.assertIn('data-testid="relief-target"', self.html)

    def test_browser_review_prepares_a_devastated_world(self):
        tool = (STATIC_DIR.parent.parent / "tools" / "ui_browser.py").read_text(encoding="utf-8")
        self.assertIn('"relief"', tool)
        self.assertIn("def _prepare_relief(", tool)
        self.assertIn("devastation=60.0", tool)

class TestBoardingCockpit(unittest.TestCase):
    """The combat card must expose a gated boarding action."""

    @classmethod
    def setUpClass(cls):
        cls.html = INDEX_HTML.read_text(encoding="utf-8")
        cls.js = APP_JS.read_text(encoding="utf-8")

    def test_combat_card_holds_a_board_button(self):
        self.assertIn('id="btnCombatBoard"', self.html)
        self.assertIn('data-testid="combat-board"', self.html)
        self.assertIn('handleCombat("board_enemy")', self.js)
        self.assertIn("btnCombatBoard", self.js)

    def test_board_button_is_gated_by_shields_hull_and_marine(self):
        for marker in ("enemy_shield <= 0", "enemy_hull <= crippledAt", 'member.role === "marine"'):
            self.assertIn(marker, self.js)

    def test_board_button_quotes_the_published_odds(self):
        self.assertIn("this.state.boarding", self.js, "the cockpit must read the snapshot's boarding report")
        self.assertIn("BOARD & CAPTURE (", self.js, "the boardable label must show the chance")
        self.assertIn("failed breach injures the marine", self.js, "the tooltip must state the failure cost")

    def test_browser_review_prepares_a_boarding_action(self):
        tool = (STATIC_DIR.parent.parent / "tools" / "ui_browser.py").read_text(encoding="utf-8")
        self.assertIn('"boarding"', tool)
        self.assertIn("def _prepare_boarding(", tool)
        self.assertIn("enemy_hull=20", tool)


class TestCombatReadTelegraph(unittest.TestCase):
    """The read button lives beside the other secondary tactics (ADR-563)."""

    @classmethod
    def setUpClass(cls):
        cls.html = INDEX_HTML.read_text(encoding="utf-8")
        cls.js = APP_JS.read_text(encoding="utf-8")

    def test_the_button_is_in_the_secondary_grid(self):
        self.assertIn('id="btnCombatRead"', self.html)
        grid = self.html.index("combat-tactics-secondary")
        self.assertGreater(self.html.index('id="btnCombatRead"'), grid)

    def test_the_label_names_the_intent_exploit(self):
        for marker in ("PIERCE GUARD", "TRACK JINK", "HALVE BARRAGE", "TELEGRAPH READY"):
            self.assertIn(marker, self.js)

    def test_the_button_disarms_while_armed(self):
        block = self.js[self.js.index("renderReadTelegraphButton(c) {"):]
        block = block[:block.index("\n    }\n") + 6]
        self.assertIn("exploit_next", block)
        self.assertIn(".disabled = armed", block)

class TestNoMarketRoute(unittest.TestCase):
    """The no-exchange panel routes to the nearest dockable station (fun F4, ADR-570)."""

    @classmethod
    def setUpClass(cls):
        cls.html = INDEX_HTML.read_text(encoding="utf-8")
        cls.js = APP_JS.read_text(encoding="utf-8")

    def test_the_empty_state_holds_a_route_button(self):
        self.assertIn('id="btnRouteStation"', self.html)
        self.assertIn('data-testid="route-station"', self.html)
        panel = self.html.index('id="noMarketMsg"')
        self.assertGreater(self.html.index('id="btnRouteStation"'), panel)

    def test_the_button_routes_to_the_nearest_station(self):
        # nearestDockableStation owns the filter; routeToNearestStation owns the post.
        start = self.js.index("nearestDockableStation() {")
        block = self.js[start:self.js.index("renderNoMarketStations() {")]
        self.assertIn("station_dockable", block)
        self.assertIn("orbit_radius", block)
        route = self.js[self.js.index("async routeToNearestStation() {"):]
        route = route[:route.index("\n    }\n") + 6]
        self.assertIn("/api/travel", route)
        self.assertIn('mode: "sublight"', route)
        self.assertIn("ship.travel", route)

    def test_the_button_names_the_station_and_hides_while_in_transit(self):
        block = self.js[self.js.index("renderNoMarketStations() {"):]
        block = block[:block.index("\n    }\n") + 6]
        self.assertIn("btnRouteStation", block)
        self.assertIn('"ROUTE TO STATION"', block)
        self.assertIn("nearest.name.toUpperCase()", block)
        self.assertIn("ship.travel", block)

class TestRefitGoalPin(unittest.TestCase):
    """A pinned refit goal keeps its credit progress visible (fun F3, ADR-569)."""

    @classmethod
    def setUpClass(cls):
        cls.html = INDEX_HTML.read_text(encoding="utf-8")
        cls.js = APP_JS.read_text(encoding="utf-8")
        cls.css = STYLE_CSS.read_text(encoding="utf-8")

    def test_the_refit_panel_holds_a_goal_strip(self):
        self.assertIn('id="arsenalGoal"', self.html)
        self.assertIn('data-testid="refit-goal"', self.html)
        self.assertIn('id="arsenalGoalText"', self.html)
        self.assertIn('id="btnClearGoal"', self.html)
        panel = self.html.index('id="tabContentArsenal"')
        self.assertGreater(self.html.index('id="arsenalGoal"'), panel)
        self.assertLess(self.html.index('id="arsenalGoal"'), self.html.index('id="arsenalList"'))

    def test_upgrade_cards_offer_a_pin_control(self):
        self.assertIn("data-goal-id=", self.js)
        self.assertIn("setRefitGoal", self.js)
        self.assertIn("clearRefitGoal", self.js)

    def test_the_goal_persists_browser_locally(self):
        self.assertIn("vfRefitGoal", self.js)
        self.assertIn("JSON.parse(localStorage.getItem(\"vfRefitGoal\")", self.js)
        self.assertIn("localStorage.setItem(\"vfRefitGoal\"", self.js)

    def test_the_goalline_names_progress_and_affordable_state(self):
        block = self.js[self.js.index("renderGoalPin() {"):]
        block = block[:block.index("\n    }\n") + 6]
        self.assertIn("GOAL READY", block)
        self.assertIn("is-affordable", block)
        self.assertIn("Math.round", block)

    def test_the_goal_line_clears_the_text_floor(self):
        block = self.css[self.css.index(".arsenal-goal {"):]
        block = block[:block.index("}")]
        self.assertIn("font-size: 0.78rem;", block)

class TestDossierEpithet(unittest.TestCase):
    """The pilot dossier quotes the commander's earned service title (ADR-554)."""

    @classmethod
    def setUpClass(cls):
        cls.html = INDEX_HTML.read_text(encoding="utf-8")
        cls.js = APP_JS.read_text(encoding="utf-8")

    def test_the_dossier_holds_an_epithet_line(self):
        self.assertIn('id="commanderEpithet"', self.html)
        self.assertIn("commanderEpithet", self.js)

    def test_the_line_reads_the_snapshot_projection(self):
        self.assertIn("this.state.progress", self.js)
        self.assertIn("epithet", self.js)
        self.assertIn("NO SERVICE TITLE YET", self.js)

    def test_the_next_title_is_shown_before_the_first_award(self):
        self.assertIn("epithet_next", self.js)
        self.assertIn("remaining", self.js)

class TestFleetPrizeCockpit(unittest.TestCase):
    """Captured prizes must be sellable from the fleet manager."""

    @classmethod
    def setUpClass(cls):
        cls.js = APP_JS.read_text(encoding="utf-8")
        cls.css = STYLE_CSS.read_text(encoding="utf-8")

    def test_fleet_manager_has_a_sell_control(self):
        self.assertIn("data-escort-sell", self.js)
        self.assertIn('"/api/fleet/escort/sell"', self.js)
        self.assertIn("sale_value", self.js)
        self.assertIn(".fleet-ship-card > div.fleet-head { grid-column: 2;", self.css)
        self.assertIn(".fleet-ship-card > div.ship-actions { grid-column: 3;", self.css)

class TestFleetVeterancyCockpit(unittest.TestCase):
    """Escort cards must show rank progress and a drydock training control."""

    @classmethod
    def setUpClass(cls):
        cls.js = APP_JS.read_text(encoding="utf-8")
        cls.css = STYLE_CSS.read_text(encoding="utf-8")

    def test_fleet_cards_show_rank_progress_and_training(self):
        for marker in (
            "fleet-veterancy",
            "fleet-rank",
            "fleet-xp-fill",
            "data-escort-train",
            '"/api/fleet/escort/train"',
            "training_cost",
        ):
            self.assertIn(marker, self.js)
        for selector in (".fleet-rank", ".fleet-xp-bar", ".fleet-xp-fill"):
            self.assertIn(selector, self.css)

    def test_fleet_cards_show_patrol_cadence(self):
        self.assertIn("patrol_sweep_ticks", self.js)
        # ADR-571 wraps the label in the shared glossary helper; the cadence suffix stays.
        self.assertIn('${this.glossaryTerm("PATROL")} ${patrolTicks}T', self.js)

    def test_fleet_cards_offer_captain_assignment(self):
        for marker in (
            "data-escort-captain-assign",
            "data-escort-captain-recall",
            '"/api/fleet/escort/captain"',
            "fleet-captain-row",
            "captain_name",
            "captain_skill",
        ):
            self.assertIn(marker, self.js)
        self.assertIn(".fleet-captain-row", self.css)

    def test_fleet_cards_offer_squadron_roles(self):
        for marker in (
            "data-escort-role",
            "data-next-role",
            '"/api/fleet/escort/role"',
            "fleet-role",
            "tactical_role",
        ):
            self.assertIn(marker, self.js)
        self.assertIn(".fleet-role", self.css)

    def test_fleet_cards_show_service_records(self):
        self.assertIn("fleet-service", self.js)
        self.assertIn("patrol_contacts", self.js)
        self.assertIn("patrol_credits", self.js)
        self.assertIn(".fleet-service", self.css)

    def test_fleet_manager_shows_monthly_upkeep(self):
        html = INDEX_HTML.read_text(encoding="utf-8")
        self.assertIn('id="fleetUpkeepLine"', html)
        self.assertIn("fleetUpkeepLine", self.js)
        self.assertIn("upkeep_per_month", self.js)
        self.assertIn(".fleet-upkeep-line", self.css)


class TestFleetStanceCockpit(unittest.TestCase):
    """Battle stance must be controllable and visible in the cockpit."""

    @classmethod
    def setUpClass(cls):
        cls.html = INDEX_HTML.read_text(encoding="utf-8")
        cls.js = APP_JS.read_text(encoding="utf-8")
        cls.css = STYLE_CSS.read_text(encoding="utf-8")

    def test_cockpit_offers_three_stance_buttons(self):
        for stance in ("balanced", "aggressive", "defensive"):
            self.assertIn(f'data-fleet-stance="{stance}"', self.html)
        self.assertIn("fleetStanceRow", self.html)
        self.assertIn("fleetStanceHint", self.html)
        self.assertIn("combatStanceLine", self.html)

    def test_stance_controls_post_to_the_existing_endpoint(self):
        self.assertIn('"/api/combat/stance"', self.js)
        self.assertIn("battle_stance", self.js)
        self.assertIn("FLEET STANCE:", self.js)

    def test_stance_layout_and_active_state_are_styled(self):
        self.assertIn(".fleet-stance-row", self.css)
        self.assertIn(".fleet-stance-btn.active", self.css)
        self.assertIn(".combat-stance-line", self.css)


class TestCaptainGambitCockpit(unittest.TestCase):
    """The combat card must offer the once-per-battle captain action."""

    @classmethod
    def setUpClass(cls):
        cls.html = INDEX_HTML.read_text(encoding="utf-8")
        cls.js = APP_JS.read_text(encoding="utf-8")

    def test_combat_card_has_a_captain_gambit_button(self):
        self.assertIn('id="btnCombatGambit"', self.html)
        self.assertIn("CAPTAIN'S GAMBIT", self.html)
        self.assertIn('"/api/combat/gambit"', self.js)
        self.assertIn("captain_gambit_used", self.js)


class TestCrewMedalsCockpit(unittest.TestCase):
    """Crew cards must show earned service medals."""

    @classmethod
    def setUpClass(cls):
        cls.js = APP_JS.read_text(encoding="utf-8")
        cls.css = STYLE_CSS.read_text(encoding="utf-8")

    def test_crew_rows_render_medals(self):
        self.assertIn("crew-medals", self.js)
        self.assertIn("m.medals", self.js)

    def test_medal_badges_are_styled(self):
        self.assertIn(".crew-medals", self.css)
        self.assertIn(".crew-medals span", self.css)


class TestMegastructureCockpit(unittest.TestCase):
    """The target card must expose megastructure restoration."""

    @classmethod
    def setUpClass(cls):
        cls.html = INDEX_HTML.read_text(encoding="utf-8")
        cls.js = APP_JS.read_text(encoding="utf-8")

    def test_target_card_has_a_restore_button(self):
        for marker in (
            'id="btnRestoreTarget"',
            '"/api/megastructure/restore"',
            "megastructure",
            "RESTORE (",
        ):
            self.assertIn(marker, self.html + self.js)


class TestOutpostSupplyCockpit(unittest.TestCase):
    """Outpost cards must expose supply hub linking and status."""

    @classmethod
    def setUpClass(cls):
        cls.js = APP_JS.read_text(encoding="utf-8")
        cls.css = STYLE_CSS.read_text(encoding="utf-8")

    def test_outpost_cards_offer_link_and_unlink(self):
        for marker in (
            "data-outpost-link",
            "data-outpost-unlink",
            '"/api/outpost/link"',
            "supply_hub_name",
            "supply_link_count",
            "outpost-supply-bar",
        ):
            self.assertIn(marker, self.js)

    def test_supply_bar_is_styled(self):
        self.assertIn(".outpost-supply-bar", self.css)
        self.assertIn(".outpost-supply-status", self.css)


class TestResearchQueueCockpit(unittest.TestCase):
    """The Empire research list must expose queue and cancel controls."""

    @classmethod
    def setUpClass(cls):
        cls.js = APP_JS.read_text(encoding="utf-8")
        cls.css = STYLE_CSS.read_text(encoding="utf-8")

    def test_research_rows_offer_queue_and_cancel(self):
        for marker in (
            "data-research-queue",
            "data-research-cancel",
            '"/api/research/queue"',
            '"/api/research/cancel"',
            "research-queue-row",
        ):
            self.assertIn(marker, self.js)
        self.assertIn(".research-queue-row", self.css)


class TestOutpostModuleCockpit(unittest.TestCase):
    """The Empire tab must expose outpost module installation."""

    @classmethod
    def setUpClass(cls):
        cls.js = APP_JS.read_text(encoding="utf-8")
        cls.css = STYLE_CSS.read_text(encoding="utf-8")

    def test_outpost_rows_offer_a_module_installer(self):
        for marker in ("data-outpost-module-select", "data-outpost-module-install", '"/api/outpost/module"', "outpost_modules"):
            self.assertIn(marker, self.js)
        self.assertIn(".outpost-module-bar", self.css)

    def test_outpost_rows_offer_crew_assignment(self):
        for marker in (
            "data-outpost-crew-select",
            "data-outpost-crew-assign",
            "data-outpost-crew-recall",
            '"/api/outpost/crew"',
            "crew_multiplier",
        ):
            self.assertIn(marker, self.js)
        for selector in (".outpost-crew-bar", ".outpost-crew-chip", ".crew-outpost"):
            self.assertIn(selector, self.css)

    def test_outpost_rows_offer_integrity_repair(self):
        for marker in (
            "data-outpost-repair",
            '"/api/outpost/repair"',
            "outpost-integrity",
            "outpost-row-actions",
        ):
            self.assertIn(marker, self.js)
        for selector in (".outpost-integrity", ".outpost-row-actions"):
            self.assertIn(selector, self.css)

    def test_outpost_rows_offer_specialization(self):
        for marker in (
            "data-outpost-spec-select",
            "data-outpost-spec-set",
            '"/api/outpost/specialize"',
            "specialization_label",
        ):
            self.assertIn(marker, self.js)
        self.assertIn(".outpost-spec-bar", self.css)

    def test_local_shipyard_shows_services_online(self):
        self.assertIn("SERVICES ONLINE", self.js)
        self.assertIn("outpost-service-badge", self.css)
        self.assertIn("SHIPYARD LINK", self.js)

class TestQuantumAutomationCockpit(unittest.TestCase):
    """The quantum freight panel must expose the auto-freight policy."""

    @classmethod
    def setUpClass(cls):
        cls.js = APP_JS.read_text(encoding="utf-8")
        cls.css = STYLE_CSS.read_text(encoding="utf-8")

    def test_quantum_panel_offers_automation_controls(self):
        for marker in (
            "quantumAutoEnabled",
            "quantumAutoMin",
            '"/api/trade/quantum/automation"',
            "handleQuantumAutomation",
        ):
            self.assertIn(marker, self.js)
        self.assertIn(".quantum-auto", self.css)


class TestTradeAutomationCockpit(unittest.TestCase):
    """The Commerce tab must expose the docked auto-trade broker."""

    @classmethod
    def setUpClass(cls):
        cls.html = INDEX_HTML.read_text(encoding="utf-8")
        cls.js = APP_JS.read_text(encoding="utf-8")
        cls.css = STYLE_CSS.read_text(encoding="utf-8")

    def test_market_tab_holds_the_broker_controls(self):
        for element_id in (
            "tradeAutomationPanel", "autoTradeCommodity", "autoTradeBuy",
            "autoTradeSell", "autoTradeQty", "btnAutoTradeEnable", "btnAutoTradeDisable",
        ):
            self.assertIn(f'id="{element_id}"', self.html)
        for marker in ("renderTradeAutomation", "handleTradeAutomation", '"/api/trade/automation"'):
            self.assertIn(marker, self.js)
        self.assertIn(".trade-automation", self.css)

class TestDiplomacyActionsCockpit(unittest.TestCase):
    """Faction rows must expose improve, gift, alliance and ceasefire actions."""

    @classmethod
    def setUpClass(cls):
        cls.js = APP_JS.read_text(encoding="utf-8")
        cls.css = STYLE_CSS.read_text(encoding="utf-8")

    def test_diplomacy_rows_offer_the_full_action_set(self):
        for marker in (
            "data-diplo-action",
            'data-diplo-action="gift"',
            'data-diplo-action="non_aggression"',
            'data-diplo-action="trade_pact"',
            'data-diplo-action="research_pact"',
            'data-diplo-action="alliance"',
            'data-diplo-action="ceasefire"',
            "handleDiplomacyAction",
            "trade_pacts",
        ):
            self.assertIn(marker, self.js)
        self.assertIn(".diplomacy-actions", self.css)
        self.assertIn("ALLIED", self.js)
        self.assertIn("PACT", self.js)
        self.assertIn("R&D", self.js)
        self.assertIn("research_pacts", self.js)
        self.assertIn("non_aggression_until", self.js)
        self.assertIn("NAP", self.js)

class TestWarBondsCockpit(unittest.TestCase):
    """War cards must explain the bond payout terms."""

    @classmethod
    def setUpClass(cls):
        cls.js = APP_JS.read_text(encoding="utf-8")
        cls.css = STYLE_CSS.read_text(encoding="utf-8")

    def test_war_cards_show_bond_terms(self):
        self.assertIn("war-bond-note", self.js)
        self.assertIn("1.5x", self.js)
        self.assertIn(".war-bond-note", self.css)


class TestCockpitReadabilityAndContrastPolish(unittest.TestCase):
    """Audio icon state, display name resolvers, Codex claimed %, card line-clamp reset, and WCAG AA faction color."""

    @classmethod
    def setUpClass(cls):
        cls.html = INDEX_HTML.read_text(encoding="utf-8")
        cls.js = APP_JS.read_text(encoding="utf-8")
        cls.css = STYLE_CSS.read_text(encoding="utf-8")

    def test_audio_toggle_uses_single_sync_helper(self):
        self.assertIn('id="audioToggleBtn" aria-pressed="true"', self.html)
        self.assertIn("syncAudioControlState()", self.js)
        body = self.js.split("syncAudioControlState() {", 1)[1].split("\n    }", 1)[0]
        self.assertIn('audioIcon.textContent = on ? "◉" : "◌"', body)
        self.assertIn('audioButton.setAttribute("aria-pressed", String(on))', body)
        self.assertNotIn('"SFX"', self.js.split("applySettingsFromUI()", 1)[1][:600])

    def test_system_and_commodity_display_names_are_resolved(self):
        self.assertIn("systemDisplayName(systemId)", self.js)
        self.assertIn("commodityDisplayName(commodityId)", self.js)
        self.assertIn("this.systemDisplayName(curChap.target_system_id)", self.js)
        self.assertIn("this.systemDisplayName(f.headquarters_system)", self.js)
        self.assertIn("this.systemDisplayName(c.headquarters_system)", self.js)
        self.assertIn("this.systemDisplayName(c.system_id)", self.js)
        self.assertIn("this.commodityDisplayName(k)", self.js)
        self.assertIn("this.commodityDisplayName(item)", self.js)

    def test_codex_badge_reports_claimed_percentage(self):
        block = self.js.split("renderCodex() {", 1)[1][:650]
        self.assertIn("const claimedPct = totals.entries ? Math.round((Number(totals.claimed || 0) / Number(totals.entries)) * 100) : 0;", block)
        self.assertIn("CLAIMED (${claimedPct}%)", block)

    def test_procurement_small_resets_line_clamp_when_overflow_visible(self):
        anchor = "#escortShopGrid .procurement-info small,"
        block = self.css.split(anchor, 1)[1].split("}", 1)[0]
        self.assertIn("display: block;", block)
        self.assertIn("-webkit-line-clamp: unset;", block)
        self.assertIn("overflow: visible;", block)

    def test_character_profile_and_message_choice_prevent_clipping(self):
        self.assertIn(".character-profile { display: grid; grid-template-columns: 60px minmax(0, 1fr);", self.css)
        self.assertIn(".character-info { display: flex; flex-direction: column; gap: 0.3rem; min-width: 0; }", self.css)
        msg_span = self.css.rsplit(".message-choice-btn span {", 1)[1].split("}", 1)[0]
        self.assertIn("text-overflow: ellipsis;", msg_span)

    def test_safe_color_lifts_precursor_watch_violet_to_wcag_aa(self):
        block = self.js.split("safeColor(value", 1)[1][:260]
        self.assertIn('"#8b5cf6"', block)
        self.assertIn('"#9d74f7"', block)


class TestModalFocusRadarAndGalaxyLayout(unittest.TestCase):
    """Modal initial input focus, keyboard-only focusin tooltips, z-index 60 combat/anomaly overlays, and radar/galaxy label obstacles."""

    @classmethod
    def setUpClass(cls):
        cls.js = APP_JS.read_text(encoding="utf-8")
        cls.css = STYLE_CSS.read_text(encoding="utf-8")

    def test_dialog_focus_prefers_form_controls_before_close_buttons(self):
        body = self.js.split("initDialogFocus() {", 1)[1][:1200]
        self.assertIn("input:not([type='hidden']), select, textarea", body)
        self.assertIn("first.focus()", body)

    def test_focusin_tooltips_only_open_after_keyboard_navigation(self):
        body = self.js.split("initTooltips() {", 1)[1][:4000]
        self.assertIn("let keyboardNav = false;", body)
        self.assertIn("if (!keyboardNav) return;", body)

    def test_combat_and_anomaly_cards_sit_in_modal_overlay_layer(self):
        self.assertRegex(self.css, r"\.combat-alert-card\s*\{[^}]*z-index:\s*60;", re.S)
        self.assertRegex(self.css, r"\.anomaly-alert-card\s*\{[^}]*z-index:\s*60;", re.S)

    def test_target_card_obstacle_includes_event_combat_and_anomaly_cards(self):
        body = self.js.split("targetCardObstacle() {", 1)[1][:1400]
        for card_id in ("navTargetCard", "eventPopupContainer", "combatCard", "anomalyCard"):
            self.assertIn(card_id, body)

    def test_galaxy_view_routes_star_labels_around_obstacles_and_neighbors(self):
        body = self.js.split("drawGalaxyView(cx, cy) {", 1)[1][:8000]
        self.assertIn("const galaxyLabelBoxes = this.targetCardObstacle();", body)
        self.assertIn("galaxyLabelBoxes.some(", body)
        self.assertIn("galaxyLabelBoxes.push(", body)

    def test_event_popups_hide_during_combat_or_anomaly_and_cap_on_short_viewports(self):
        body = self.js.split("renderEventPopups() {", 1)[1][:700]
        self.assertIn("this.state.active_combat || this.state.active_anomaly", body)
        self.assertIn("const maxPopups = window.innerHeight < 820 ? 1 : 3;", body)


class TestBeginnerCockpitCompaction(unittest.TestCase):
    """Cadet Academy GUIDE ME control and default disclosures for Market filters, Escort Wing, Field Fabrication, and Story panels."""

    @classmethod
    def setUpClass(cls):
        cls.html = INDEX_HTML.read_text(encoding="utf-8")
        cls.js = APP_JS.read_text(encoding="utf-8")
        cls.css = STYLE_CSS.read_text(encoding="utf-8")

    def test_cadet_banner_has_guide_me_button_and_handler(self):
        self.assertIn('id="btnCadetGuide"', self.html)
        self.assertIn("GUIDE ME", self.html)
        self.assertIn("handleGuideCadet()", self.js)
        self.assertIn('action: "tutorial_guide"', self.js)
        self.assertIn(".btn-cadet-guide", self.css)

    def test_market_fleet_ship_and_story_use_default_disclosures(self):
        for toggle_id, panel_id in (
            ("btnToggleMarketFilters", "marketFilterDetails"),
            ("btnToggleEscorts", "escortDetails"),
            ("btnToggleFabrication", "fabricationDetails"),
            ("btnToggleVoid", "voidBody"),
            ("btnToggleTransmissions", "transmissionsDetails"),
        ):
            self.assertIn(f'id="{toggle_id}"', self.html)
            self.assertIn(f'id="{panel_id}" hidden', self.html)
            self.assertIn(f"this.{toggle_id}", self.js)
        self.assertIn(".ship-interior-panel.is-collapsed { min-height: 0; max-height: none; }", self.css)


class TestJettisonOreControl(unittest.TestCase):
    """The cockpit offers the jettison the hold-full message recommends (ADR-356)."""

    @classmethod
    def setUpClass(cls):
        cls.html = INDEX_HTML.read_text(encoding="utf-8")
        cls.js = APP_JS.read_text(encoding="utf-8")
        cls.css = STYLE_CSS.read_text(encoding="utf-8")

    def test_the_control_sits_with_field_fabrication(self):
        self.assertIn('id="btnJettisonOre"', self.html)
        self.assertIn("JETTISON TITANIUM (1x Ti)", self.html)
        self.assertIn('class="btn-fabricate btn-jettison"', self.html)

    def test_the_handler_posts_the_documented_jettison_route(self):
        block = self.js.split("    async handleJettisonOre() {", 1)[1].split("    async handleDistress() {", 1)[0]
        self.assertIn('"/api/inventory/jettison"', block)
        self.assertIn('item_id: "titanium", quantity: 1', block)
        self.assertIn("this.state = json.state;", block)
        self.assertIn("this.renderHUD();", block)
        self.assertIn('document.getElementById("btnJettisonOre")', self.js)

    def test_the_destructive_action_reads_as_a_warning(self):
        self.assertIn(".btn-fabricate.btn-jettison {", self.css)
        self.assertIn(".btn-fabricate.btn-jettison:hover,", self.css)


class TestDroneYieldBadgeHonesty(unittest.TestCase):
    """A full hold shows ore as waiting rather than ready (ADR-357)."""

    @classmethod
    def setUpClass(cls):
        cls.js = APP_JS.read_text(encoding="utf-8")
        cls.css = STYLE_CSS.read_text(encoding="utf-8")

    def test_ore_waiting_is_derived_from_free_volume(self):
        block = self.js.split("const oreHeld", 1)[1].split("card.innerHTML", 1)[0]
        self.assertIn("cargo_free_volume", block)
        self.assertIn("const oreWaiting = oreHeld > 0 && holdFree < 2;", block)

    def test_both_states_are_written_and_explained(self):
        self.assertIn("ORE WAITING //", self.js)
        self.assertIn("CR READY", self.js)
        self.assertIn("ORE WAITING", self.js)
        self.assertIn("jettison titanium in SHIP", self.js)
        self.assertIn('oreWaiting ? " is-waiting" : ""', self.js)

    def test_the_waiting_badge_is_styled_distinctly(self):
        self.assertIn(".drone-yield-badge.is-waiting {", self.css)

class TestSupplyLockerControl(unittest.TestCase):
    """The SHIP tab's supply locker buys and uses station consumables (ADR-368/369)."""

    @classmethod
    def setUpClass(cls):
        cls.html = INDEX_HTML.read_text(encoding="utf-8")
        cls.js = APP_JS.read_text(encoding="utf-8")
        cls.css = STYLE_CSS.read_text(encoding="utf-8")

    def test_the_locker_sits_in_the_ship_tab_after_fabrication(self):
        self.assertIn('id="btnToggleSupplies"', self.html)
        self.assertIn('id="supplyDetails" hidden', self.html)
        self.assertIn('id="supplyList"', self.html)
        self.assertIn("SUPPLY LOCKER", self.html)
        self.assertLess(self.html.index("btnJettisonOre"), self.html.index("btnToggleSupplies"))
        self.assertLess(self.html.index("btnToggleSupplies"), self.html.index("tabContentEmpire"))

    def test_the_disclosure_is_wired(self):
        self.assertIn('this.btnToggleSupplies = document.getElementById("btnToggleSupplies");', self.js)
        self.assertIn('[this.btnToggleSupplies, this.supplyDetails],', self.js)

    def test_render_ship_renders_the_locker(self):
        block = self.js.split("    renderShip() {", 1)[1].split("    renderShipInterior(", 1)[0]
        self.assertIn("this.renderSupplies();", block)

    def test_the_locker_is_built_from_the_catalog_and_manifest(self):
        block = self.js.split("    renderSupplies() {", 1)[1].split("    async handleSupply(", 1)[0]
        self.assertIn("this.state.catalog_items", block)
        self.assertIn('item.category === "consumable"', block)
        self.assertIn("this.state.inventory_manifest", block)
        self.assertIn("(this.state.drydock || {}).docked", block)
        self.assertIn('data-supply="buy"', block)
        self.assertIn('data-supply="use"', block)

    def test_each_use_effect_has_an_honest_gate(self):
        block = self.js.split("    renderSupplies() {", 1)[1].split("    async handleSupply(", 1)[0]
        for effect in ("repair_hull", "recharge_shield", "refuel", "evade_combat"):
            self.assertIn(f'"{effect}"', block)
        self.assertIn("Hull is already at maximum.", block)
        self.assertIn("Shields are already full.", block)
        self.assertIn("Fuel tanks are already full.", block)
        self.assertIn("Only usable during hostile combat.", block)

    def test_the_buttons_post_the_inventory_routes(self):
        block = self.js.split("    async handleSupply(action, itemId) {", 1)[1].split("    renderMarketTable() {", 1)[0]
        self.assertIn('"/api/inventory/buy"', block)
        self.assertIn('"/api/inventory/use"', block)
        self.assertIn("quantity: 1", block)

    def test_the_rows_are_styled(self):
        for selector in (".supply-list {", ".supply-row {", ".supply-price {",
                         ".supply-actions .btn-hud {"):
            self.assertIn(selector, self.css)

class TestCombatDecoyControl(unittest.TestCase):
    """A held ECM decoy is usable from the combat card, not just the Ship tab (ADR-370)."""

    @classmethod
    def setUpClass(cls):
        cls.html = INDEX_HTML.read_text(encoding="utf-8")
        cls.js = APP_JS.read_text(encoding="utf-8")

    def test_the_decoy_sits_with_the_secondary_combat_tactics(self):
        self.assertIn('id="btnCombatDecoy"', self.html)
        self.assertLess(self.html.index("btnCombatGambit"), self.html.index("btnCombatDecoy"))
        self.assertLess(self.html.index("btnCombatDecoy"), self.html.index("combatSubsystemsRow"))

    def test_the_control_is_wired_to_the_inventory_route(self):
        self.assertIn('this.btnCombatDecoy = document.getElementById("btnCombatDecoy");', self.js)
        self.assertIn(
            'this.btnCombatDecoy.addEventListener("click", () => this.handleCombatItem("decoy_countermeasure"));',
            self.js,
        )
        block = self.js.split("    async handleCombatItem(itemId) {", 1)[1].split("    async handleCombat(", 1)[0]
        self.assertIn('"/api/inventory/use"', block)
        self.assertIn("item_id: itemId", block)

    def test_the_button_state_reads_the_hold_and_explains_the_gate(self):
        block = self.js.split("if (this.btnCombatDecoy) {", 1)[1].split("if (this.btnCombatFlee)", 1)[0]
        self.assertIn("decoy_countermeasure", block)
        self.assertIn("this.btnCombatDecoy.disabled", block)
        self.assertIn("Buy an ECM decoy at a station terminal", block)
        self.assertIn("this.btnCombatDecoy.textContent", block)

    def test_the_low_fuel_flee_names_the_decoy_alternative(self):
        block = self.js.split("if (this.btnCombatFlee) {", 1)[1].split("if (this.btnCombatGambit)", 1)[0]
        self.assertIn("deploy an ECM decoy", block)

