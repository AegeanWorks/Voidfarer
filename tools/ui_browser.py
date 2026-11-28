"""
Drive the real VoidFarer cockpit in Edge through Playwright.

This is the visual-review driver: it starts the real server in-process, opens the real page in
a Playwright browser at an exact viewport, drives the requested game state, and writes a true
browser screenshot plus console/layout evidence. It is a developer tool and an optional
dev-only dependency (`pip install playwright`); the game runtime stays zero-dependency.

Usage: python tools/ui_browser.py --viewports desktop --scenario cockpit --out DIR
       python tools/ui_browser.py --scenario target --tab market --headed
"""

from __future__ import annotations

import argparse
import json
import shutil
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence

PROJECT_DIR = Path(__file__).resolve().parent.parent
STATIC_DIR = PROJECT_DIR / "voidfarer" / "static"
if str(PROJECT_DIR) not in sys.path:
    sys.path.insert(0, str(PROJECT_DIR))

from voidfarer.crew import recruit_crew_member  # noqa: E402
from voidfarer.engine import SimulationEngine  # noqa: E402
from voidfarer.galaxy import ANOMALIES_CATALOG  # noqa: E402
from voidfarer.models import (  # noqa: E402
    AnomalyEncounter, CombatEncounter, SignalChainState, TutorialState,
)
from voidfarer.signal_chain import FRAGMENTS  # noqa: E402
from voidfarer.server import VoidFarerHandler, start_background_server  # noqa: E402
from voidfarer.storage import StorageManager  # noqa: E402
from tools.ui_audit import TABS, VIEWPORTS  # noqa: E402

SCENARIOS = ("cockpit", "menu", "settings", "character", "target", "event", "combat", "boarding", "galaxy", "death", "ability", "surface", "waypoint", "vector", "relief", "customs", "chain")
TAB_IDS = {
    "player": "tabBtnPlayer",
    "skills": "tabBtnSkills",
    "crew": "tabBtnCrew",
    "ship": "tabBtnShip",
    "market": "tabBtnMarket",
    "arsenal": "tabBtnArsenal",
    "fleet": "tabBtnFleet",
    "contracts": "tabBtnContracts",
    "empire": "tabBtnEmpire",
    "quests": "tabBtnQuests",
    "ai": "tabBtnAI",
    "depot": "tabBtnDepot",
    "messages": "tabBtnMessages",
    "story": "tabBtnStory",
    "factions": "tabBtnFactions",
    "codex": "tabBtnCodex",
}


def _open_cockpit(page: Any, scenario: str, tab: str, timeout: int, weapon: str = "") -> None:
    """Wait for the cockpit and move it into the requested review state."""
    page.wait_for_function("() => Boolean(window.cockpit)", timeout=timeout)
    page.wait_for_function("() => document.readyState === 'complete'", timeout=timeout)
    page.wait_for_timeout(700)
    if scenario != "menu":
        page.evaluate(
            """() => {
                const cockpit = window.cockpit;
                cockpit.gameStarted = true;
                cockpit.closeMainMenu();
                if (cockpit.fetchGalaxy) cockpit.fetchGalaxy();
                if (cockpit.refreshState) cockpit.refreshState(true);
            }"""
        )
        page.wait_for_timeout(1200)
    if scenario == "settings":
        page.evaluate("() => window.cockpit.openSettings()")
        page.wait_for_timeout(500)
    elif scenario == "character":
        page.evaluate("() => window.cockpit.openCharacterCreation()")
        page.wait_for_timeout(500)
    elif scenario == "target":
        page.evaluate(
            """async () => {
                const cockpit = window.cockpit;
                const bodies = (cockpit.state.current_system && cockpit.state.current_system.bodies) || [];
                const orbitingId = cockpit.state.ship && cockpit.state.ship.orbiting_body_id;
                const body = bodies.find(item => item.id !== orbitingId && item.body_type !== "star") || bodies[0];
                if (body) {
                    cockpit.selectedTarget = body;
                    cockpit.selectedType = "body";
                    cockpit.updateTargetCard();
                    if (cockpit.refreshTransitPreview) {
                        await cockpit.refreshTransitPreview(body.id);
                    }
                }
            }"""
        )
        page.wait_for_timeout(700)
    elif scenario == "vector":
        page.evaluate(
            """() => {
                const cockpit = window.cockpit;
                cockpit.selectedTarget = { au: 4.2, angle: -2.4 };
                cockpit.selectedType = "point";
                cockpit.updateTargetCard();
            }"""
        )
        page.wait_for_timeout(700)
    elif scenario == "relief":
        page.evaluate(
            """() => {
                const cockpit = window.cockpit;
                const bodies = (cockpit.state.current_system && cockpit.state.current_system.bodies) || [];
                const body = bodies.find(item => Number(item.population || 0) > 0);
                if (body) {
                    cockpit.selectedTarget = body;
                    cockpit.selectedType = "body";
                    cockpit.updateTargetCard();
                }
            }"""
        )
        page.wait_for_timeout(700)
    elif scenario == "surface":
        page.evaluate(
            """async () => {
                const cockpit = window.cockpit;
                if (cockpit.refreshState) await cockpit.refreshState(true);
                const report = cockpit.state && cockpit.state.surface_report;
                const landedId = report && report.body ? report.body.id : null;
                const bodies = (cockpit.state && cockpit.state.current_system && cockpit.state.current_system.bodies) || [];
                const body = bodies.find(item => item.id === landedId);
                if (body) {
                    cockpit.selectedTarget = body;
                    cockpit.selectedType = "body";
                    cockpit.updateTargetCard();
                    cockpit.renderSurfaceOps();
                }
                if (cockpit.renderEventPopups) cockpit.renderEventPopups();
            }"""
        )
        page.wait_for_timeout(900)
    elif scenario == "event":
        page.evaluate(
            """() => {
                const cockpit = window.cockpit;
                cockpit.state.undismissed_events = [
                    { id: "audit-signal", kind: "exploration", tick: 0,
                      title: "Anomalous Signal Detected",
                      message: "A harmonic pulse repeats beneath the quantum noise in the outer system." },
                    { id: "audit-contract", kind: "trade", tick: 0,
                      title: "Commodity Contract Fulfilled",
                      message: "Sol Logistics confirms the titanium delivery. Payment is ready at the exchange." }
                ];
                cockpit.renderEventPopups();
                cockpit.gameStarted = false;
            }"""
        )
        page.wait_for_timeout(500)
    elif scenario == "galaxy":
        page.evaluate(
            """() => {
                const button = document.getElementById("viewGalaxyBtn");
                if (button) {
                    button.click();
                } else {
                    window.cockpit.viewMode = "GALAXY";
                    window.cockpit.drawRadar();
                }
            }"""
        )
        page.wait_for_timeout(900)
    elif scenario == "death":
        page.evaluate(
            """() => {
                const cockpit = window.cockpit;
                cockpit.showDeathOverlay();
                cockpit.gameStarted = false;
            }"""
        )
        page.wait_for_timeout(700)
    elif scenario == "ability":
        page.evaluate(
            """async () => {
                const cockpit = window.cockpit;
                if (cockpit.useAbilityQuick) {
                    await cockpit.useAbilityQuick("overclock");
                }
            }"""
        )
        page.wait_for_timeout(900)
    elif scenario == "boarding":
        page.wait_for_timeout(500)
    elif scenario == "combat":
        page.evaluate(
            """(wep) => {
                // The tactical canvas reads state.active_combat, so seed the real state
                // instead of only faking the card DOM.
                if (window.cockpit && window.cockpit.state) {
                    if (wep && window.cockpit.state.ship) {
                        window.cockpit.state.ship.primary_weapon = wep;
                    }
                    window.cockpit.state.active_combat = {
                        enemy_name: "Corsair Marauder",
                        enemy_class: "Marauder",
                        faction_id: "outlaw_corsairs",
                        enemy_hull: 72,
                        enemy_max_hull: 80,
                        enemy_shield: 18,
                        enemy_max_shield: 30,
                    };
                    window.cockpit.renderHUD();
                    // Show one firing frame so the review proves the beam and impact FX.
                    window.cockpit.combatFlash = {target: "enemy", color: "#ffd166", fired: false};
                    window.cockpit.combatBeamUntil = performance.now() + 1200;
                }
                const card = document.getElementById("combatCard");
                if (card) card.style.display = "flex";
                const title = document.getElementById("combatEnemyTitle");
                if (title) title.textContent = "Corsair Marauder";
                const faction = document.getElementById("combatEnemyFaction");
                if (faction) faction.textContent = "FACTION: OUTLAW";
                const hp = document.getElementById("combatEnemyHp");
                if (hp) hp.textContent = "72 / 80";
                const bar = document.getElementById("combatEnemyBar");
                if (bar) bar.style.width = "90%";
                const shield = document.getElementById("combatShieldContainer");
                if (shield) shield.style.display = "flex";
                const shieldValue = document.getElementById("combatEnemyShield");
                if (shieldValue) shieldValue.textContent = "18 / 30";
                const shieldBar = document.getElementById("combatEnemyShieldBar");
                if (shieldBar) shieldBar.style.width = "60%";
                // Hold the review state without stopping the RAF or opening the menu.
                if (window.cockpit) window.cockpit.refreshInFlight = true;
            }""",
            weapon,
        )
        page.wait_for_timeout(500)
    elif scenario == "customs":
        # The encounter is installed in the engine (_prepare_customs), so the cockpit renders
        # the same unified blocking-encounter card a real interdiction produces.
        page.wait_for_timeout(700)

    if tab and scenario in ("cockpit", "chain"):
        page.evaluate("(name) => window.cockpit.switchRightTab(name)", tab)
        page.wait_for_timeout(900)


def _metrics(page: Any) -> Dict[str, Any]:
    """Return viewport, scroll, element and tiny-text counts from the live page."""
    return page.evaluate(
        """() => {
            const root = document.documentElement;
            const elements = Array.from(document.querySelectorAll("body *"));
            const tinyElements = elements.filter(element => {
                const style = getComputedStyle(element);
                const rect = element.getBoundingClientRect();
                const text = Array.from(element.childNodes).some(node =>
                    node.nodeType === 3 && node.textContent.trim());
                return rect.width > 0 && rect.height > 0 && text && parseFloat(style.fontSize) < 12;
            }).map(element => ({
                el: element.tagName.toLowerCase() + (element.id ? "#" + element.id : ""),
                fontSize: parseFloat(getComputedStyle(element).fontSize),
                text: (element.innerText || element.textContent || "").trim().slice(0, 80)
            }));
            const eventNode = document.getElementById("eventPopupContainer");
            const combatNode = document.getElementById("combatCard");
            return {
                viewport: [innerWidth, innerHeight],
                scroll: [root.scrollWidth, root.scrollHeight],
                horizontal: root.scrollWidth > innerWidth + 1,
                elements: elements.length,
                tinyText: tinyElements.length,
                tinyDetails: tinyElements.slice(0, 40),
                eventPopup: eventNode ? {
                    display: getComputedStyle(eventNode).display,
                    text: (eventNode.innerText || "").slice(0, 200)
                } : null,
                combatCard: combatNode ? {
                    display: getComputedStyle(combatNode).display,
                    text: (combatNode.innerText || "").slice(0, 200)
                } : null
            };
        }"""
    )


def _click_probe(page: Any) -> Dict[str, Any]:
    """Enumerate every cockpit control through the shipped click map and prove handles are unique."""
    controls = page.evaluate("() => window.voidfarerClickMap ? window.voidfarerClickMap() : []")
    testids = [str(control.get("testid") or "") for control in controls]
    duplicates = sorted({testid for testid in testids if testids.count(testid) > 1})
    missing = sum(1 for testid in testids if not testid)
    visible = [control for control in controls if not control.get("hidden")]
    clickable = [control for control in visible if not control.get("disabled")]
    return {
        "total": len(controls),
        "visible": len(visible),
        "clickable": len(clickable),
        "missing_testid": missing,
        "duplicates": duplicates,
        "sample": [control.get("testid") for control in visible[:8]],
    }


def _run_viewport(browser: Any, url: str, name: str, viewport: tuple[int, int],
                  scenario: str, tab: str, out: Path, timeout: int,
                  scroll: str = "top", click_map: bool = False, weapon: str = "") -> Dict[str, Any]:
    """Open one real browser viewport, drive it and capture a true screenshot."""
    context = browser.new_context(
        viewport={"width": viewport[0], "height": viewport[1]},
        device_scale_factor=1,
        color_scheme="dark",
    )
    page = context.new_page()
    errors: List[str] = []

    def on_console(message: Any) -> None:
        if message.type == "error":
            errors.append(f"console: {message.text}")

    page.on("console", on_console)
    page.on("pageerror", lambda error: errors.append(f"pageerror: {error}"))
    page.on("response", lambda response: errors.append(f"http {response.status}: {response.url}")
            if response.status >= 400 else None)
    page.on("requestfailed", lambda request: errors.append(
        f"requestfailed: {request.url} // {request.failure}"))
    label = name if scenario == "cockpit" else f"{name}-{scenario}"
    if weapon and scenario == "combat":
        label += f"-{weapon}"
    if tab and scenario == "cockpit":
        label += f"-{tab}"
    if scroll == "bottom":
        label += "-bottom"
    target = out / f"{label}.png"
    try:
        page.goto(url, wait_until="domcontentloaded", timeout=timeout)
        _open_cockpit(page, scenario, tab, timeout, weapon)
        if scroll == "bottom":
            page.evaluate("() => { const el = document.querySelector('.terminal-content-stack'); if (el) el.scrollTop = el.scrollHeight; }")
            page.wait_for_timeout(300)
        page.screenshot(path=str(target), full_page=False, animations="disabled")
        metrics = _metrics(page)
        clicks = _click_probe(page) if click_map else None
    finally:
        context.close()
    return {
        "name": label,
        "scenario": scenario,
        "tab": tab or None,
        "scroll": scroll,
        "viewport": list(viewport),
        "screenshot": target.name,
        "errors": errors,
        "clicks": clicks,
        **metrics,
    }


def _prepare_boarding(engine: SimulationEngine) -> bool:
    """Put a marine aboard and a crippled hostile in front of the flagship."""
    crew = engine.state.ship.crew
    if not any(member.role == "marine" and member.status == "active" for member in crew):
        crew = crew + (recruit_crew_member("marine", 42, len(crew)),)
    combat = CombatEncounter(
        id="browser_boarding",
        enemy_name="Crippled Corsair",
        enemy_class="Assault Frigate",
        enemy_hull=20,
        enemy_max_hull=100,
        enemy_damage=12,
        bounty_credits=500,
        salvage_commodity="titanium",
        enemy_shield=0,
        enemy_max_shield=0,
        faction_id="outlaw_corsairs",
        special_ability="none",
    )
    engine.state = engine._clone_state(
        ship=engine._clone_ship(crew=crew),
        active_combat=combat,
    )
    engine.pause_time()
    return True


def _prepare_chain(engine: SimulationEngine) -> bool:
    """Install one recovered fragment and the next Precursor anomaly for review."""
    catalog = {entry["id"]: entry for entry in ANOMALIES_CATALOG}
    if len(FRAGMENTS) < 2 or FRAGMENTS[1].anomaly_id not in catalog:
        return False
    engine.state = engine._clone_state(
        ship=engine._clone_ship(
            tutorial=TutorialState(active=False, completed=True)
        ),
        active_anomaly=AnomalyEncounter.from_dict(catalog[FRAGMENTS[1].anomaly_id]),
        signal_chain=SignalChainState(fragments=(FRAGMENTS[0].id,)),
    )
    return True


def _prepare_customs(engine: SimulationEngine) -> bool:
    """Install a real customs interdiction so the unified encounter card can be reviewed."""
    from voidfarer.models import CustomsEncounter

    system = engine.current_system
    engine.state = engine._clone_state(active_customs=CustomsEncounter(
        id="customs_review",
        faction=system.faction or "Sol Coalition",
        system_id=system.id,
        system_name=system.name,
        patrol_vessel="Customs Cutter 'Vigilant'",
        contraband_found={"xenoliths": 2},
        fine_amount=1450,
        bribe_amount=750,
        description="Customs Cutter 'Vigilant' hails your ship with tactical locks engaged: "
                    "'Unscheduled cargo signature detected. Stand by for interdiction inspection.'",
    ))
    return engine.state.active_customs is not None


def _prepare_relief(engine: SimulationEngine) -> Optional[str]:
    """Devastate an inhabited Sol world and put the flagship in orbit for the target card."""
    from dataclasses import replace

    body = next(
        (candidate for candidate in engine.current_system.bodies if candidate.population > 0),
        None,
    )
    if body is None:
        return None
    systems = dict(engine.state.systems)
    system = systems[engine.current_system.id]
    systems[system.id] = replace(
        system,
        bodies=tuple(
            replace(candidate, devastation=60.0) if candidate.id == body.id else candidate
            for candidate in system.bodies
        ),
    )
    engine.state = engine._clone_state(
        systems=systems,
        ship=engine._clone_ship(
            orbiting_body_id=body.id,
            credits=5000,
            cargo={"medicines": 2, "hydroponics": 2, "fuel_cells": 1},
        ),
    )
    engine.pause_time()
    return body.id


def _prepare_surface(engine: SimulationEngine) -> Optional[str]:
    """Put the live engine on a landed body so the surface-ops panel has real data."""
    landable = [body for body in engine.current_system.bodies if getattr(body, "landable", False)]
    if not landable:
        return None
    target = landable[0]
    ok, _ = engine.start_travel(target.id, mode="quantum")
    if not ok:
        return None
    for _ in range(5):
        if engine.state.ship.orbiting_body_id == target.id:
            break
        engine.tick(1)
    ok, _ = engine.land_on_body(target.id)
    for event in list(getattr(engine.state, "events", [])):
        engine.dismiss_event(event.id)
    engine.pause_time()
    return target.id if ok else None


def _prepare_waypoint(engine: SimulationEngine) -> bool:
    """Fly the flagship to an open-space vector so the void anchor is on screen."""
    ok, _ = engine.start_travel_to_point(5.0, 0.0, "quantum")
    if not ok:
        return False
    for _ in range(4):
        if engine.state.ship.waypoint_au > 0 and engine.state.ship.travel is None:
            break
        engine.tick(1)
    engine.pause_time()
    return engine.state.ship.travel is None and engine.state.ship.waypoint_au > 0


def _prepare_factions(engine: SimulationEngine) -> bool:
    """Advance a fresh campaign until the Coalition is at war, so the petition control renders."""
    def coalition_at_war() -> bool:
        return any(
            war.active and "sol_coalition" in (war.attacker_id, war.defender_id)
            for war in engine.state.wars
        )
    for _ in range(400):
        if coalition_at_war():
            return True
        engine.tick(1)
    return coalition_at_war()


def main(argv: Optional[Sequence[str]] = None) -> int:
    """Run the browser review driver and write screenshots plus a small JSON report."""
    parser = argparse.ArgumentParser(description="Playwright browser review for VoidFarer")
    parser.add_argument("--out", default=str(Path(tempfile.gettempdir()) / "voidfarer_browser"))
    parser.add_argument("--viewports", default="desktop,laptop,short")
    parser.add_argument("--scenario", default="cockpit", choices=SCENARIOS)
    parser.add_argument("--tab", default="", choices=("",) + TABS)
    parser.add_argument("--timeout", type=int, default=30000, help="milliseconds per page step")
    parser.add_argument("--scroll", default="top", choices=("top", "bottom"),
                        help="scroll the terminal content to the top or bottom")
    parser.add_argument("--headed", action="store_true", help="show the browser window")
    parser.add_argument("--channel", default="msedge", help="Playwright browser channel")
    parser.add_argument("--weapon", default="", help="fitted primary weapon override for combat review")
    parser.add_argument("--click-map", action="store_true",
                        help="enumerate every cockpit control via window.voidfarerClickMap()")
    args = parser.parse_args(argv)

    names = [name.strip() for name in args.viewports.split(",") if name.strip()]
    unknown = [name for name in names if name not in VIEWPORTS]
    if unknown:
        print(f"Why: unknown viewport(s): {', '.join(unknown)}.")
        print(f"Fix: choose from {', '.join(VIEWPORTS)}.")
        return 2
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("Why: Playwright is not installed; the real-browser review needs it.")
        print("Fix: run `python -m pip install playwright` once for development.")
        return 2

    out = Path(args.out).expanduser().resolve()
    out.mkdir(parents=True, exist_ok=True)
    workdir = Path(tempfile.mkdtemp(prefix="voidfarer_browser_"))
    handle = None
    reports: List[Dict[str, Any]] = []
    try:
        storage = StorageManager(workdir / "save")
        engine = SimulationEngine(state=storage.load())
        handle = start_background_server(engine, storage, port=0)
        if handle is None:
            print("Why: the cockpit server could not bind a local port.")
            print("Fix: stop the process holding the port or retry.")
            return 1
        VoidFarerHandler.static_dir = STATIC_DIR
        engine.allow_decision_events = False
        engine.pause_time()
        if args.scenario == "surface" and _prepare_surface(engine) is None:
            print("Why: no landable body was available for the surface scenario.")
            print("Fix: retry with a save that has a habitable body in the current system.")
            return 1
        if args.scenario == "chain" and not _prepare_chain(engine):
            print("Why: the Precursor chain scenario could not install an anomaly.")
            print("Fix: retry with a fresh campaign.")
            return 1
        if args.scenario == "customs" and not _prepare_customs(engine):
            print("Why: the customs scenario could not install an interdiction.")
            print("Fix: retry with a fresh campaign.")
            return 1
        if args.scenario == "relief" and _prepare_relief(engine) is None:
            print("Why: no inhabited body was available for the relief scenario.")
            print("Fix: retry with a save that has a settled world in the current system.")
            return 1
        if args.scenario == "boarding" and not _prepare_boarding(engine):
            print("Why: the boarding scenario could not prepare a hostile and a marine.")
            print("Fix: retry with a fresh campaign.")
            return 1
        if args.tab == "factions" and not _prepare_factions(engine):
            print("Why: the Coalition was not at war within 400 ticks for the factions review.")
            print("Fix: retry with a different seed or review another tab.")
            return 1
        if args.scenario == "waypoint" and not _prepare_waypoint(engine):
            print("Why: the flagship could not reach an open-space vector for the waypoint review.")
            print("Fix: retry with a fresh save or another scenario.")
            return 1
        url = f"http://127.0.0.1:{handle.port}/"
        with sync_playwright() as playwright:
            try:
                browser = playwright.chromium.launch(channel=args.channel, headless=not args.headed)
            except Exception as exc:
                print(f"Why: the real browser could not launch ({exc}).")
                print("Fix: install Microsoft Edge or pass another Playwright channel.")
                return 2
            try:
                for name in names:
                    report = _run_viewport(browser, url, name, VIEWPORTS[name], args.scenario,
                                           args.tab, out, args.timeout, args.scroll, args.click_map, args.weapon)
                    reports.append(report)
                    clicks = report.get("clicks")
                    click_note = ""
                    if clicks:
                        click_note = (f" clicks {clicks['total']} (visible {clicks['visible']}, "
                                      f"missing {clicks['missing_testid']}, dup {len(clicks['duplicates'])})")
                    print(f"{report['name']}: errors {len(report['errors'])} "
                          f"hscroll {int(report['horizontal'])} tiny {report['tinyText']}{click_note} -> "
                          f"{out / report['screenshot']}")
                    if clicks and (clicks["missing_testid"] or clicks["duplicates"]):
                        print("Why: a cockpit control has no stable handle for automated play.")
                        print("Fix: give it an id/data-testid or a data hook the click map can read.")
                        return 1
            finally:
                browser.close()
        payload = {
            "generated_at": datetime.now(timezone.utc).isoformat(),
            "driver": "playwright",
            "channel": args.channel,
            "viewports": reports,
        }
        (out / "report.json").write_text(json.dumps(payload, indent=2), encoding="utf-8")
        lines = ["# VoidFarer real-browser review", ""]
        lines.append("| State | Viewport | Errors | H-scroll | Tiny<12 | Screenshot |")
        lines.append("|---|---|---|---|---|---|")
        for report in reports:
            width, height = report["viewport"]
            lines.append(f"| {report['name']} | {width}x{height} | {len(report['errors'])} "
                         f"| {int(report['horizontal'])} | {report['tinyText']} "
                         f"| {report['screenshot']} |")
        (out / "report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
        print(f"Report: {out / 'report.md'}")
        return 0
    finally:
        if handle is not None:
            handle.stop()
        VoidFarerHandler.static_dir = STATIC_DIR
        shutil.rmtree(workdir, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main())
