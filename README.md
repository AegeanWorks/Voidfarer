# VoidFarer

<!-- aegean:media:start -->
<p align="center"><img src="assets/social-preview.png" alt="Voidfarer social preview" width="100%"></p>
<p align="center"><a href="LICENSE"><img src="https://img.shields.io/badge/license-AGL--1.1-7048e8" alt="License"></a> <a href="https://github.com/AegeanWorks/AIKit"><img src="https://img.shields.io/badge/AIKit-integrated-6f42c1" alt="AIKit Integrated"></a></p>
<!-- aegean:media:end -->


> **Autonomous Deep-Space Fleet, Procedural Galaxy & Windows Cockpit Simulator.**

VoidFarer is a zero-dependency, local space flight and exploration simulation. Explore systems, route reactor power, board derelicts, scoop fuel, command drones, fit upgrades, fight AI and trade, from an ANSI REPL or Windows cockpit.

---

## ⚡ 30-Second Cold-Start Quick Reference

### 🎮 1-Click Instant Game Launch (Windows)
Double-click or run either batch launcher directly from Windows Explorer or Terminal:
```cmd
play.bat        # Interactive Mission Launcher (defaults to Windows Cockpit & auto-opens browser)
voidfarer.bat   # CLI passthrough launcher (e.g. `voidfarer.bat status`, `voidfarer.bat repl`)
```

- **Runtime Prerequisites**: Windows 10/11 and Python 3.10+ (Standard Library only; zero third-party packages required).
- **Canonical Regression Shield Gate**:
  ```bash
  python aikit.py check voidfarer
  ```
- **UI inventory proof**: `python tools/ui_inventory.py`

### 🛠️ AIKit Commands (run from the AIKit folder)
| Role | Command |
|---|---|
| Status, task and gates | `python aikit.py status voidfarer` |
| Phase 4: every gate | `python aikit.py check voidfarer` |
| Repair memory and map, then check | `python aikit.py fix voidfarer` |
| Resume an interrupted task | `python aikit.py resume voidfarer` |
| Bounded cockpit UI task | `python aikit.py ui begin voidfarer --surface cockpit` (then `ui verify`) |

---

## 📦 What's Inside

```text
voidfarer/
├── .aikit/               <- project memory: record, ledger, decisions
│   ├── codebase_map.md   <- AST-generated symbol map
│   ├── decisions.md      <- monotonic ADR register
│   ├── guidelines.md     <- project-specific guidelines
│   ├── improvement_campaign.md <- cycle record: findings, proof and commands
│   ├── project.json      <- stack and gate configuration
│   ├── media.json        <- approved brand asset manifest
│   ├── ui.json           <- committed cockpit UI surface contract
│   ├── ui_history.json   <- append-only UI task evidence
│   ├── reforge.json      <- crash-safe audit run and repair history
│   └── task_ledger.json  <- power-loss safe task state
├── docs/                 <- comprehensive system design & research
│   ├── COCKPIT.md        <- Windows cockpit panels, controls and launch options
│   ├── ATTENTION_MECHANICS_LITERATURE_REVIEW.md <- behavioral psychology review
│   ├── NARRATIVE_AND_TUTORIAL_LITERATURE_REVIEW.md <- cognitive load & narrative review
│   └── state_machines.md <- implicit machines, findings and proposals
├── .gitignore            <- transient state & python caches excluded
├── LICENSE               <- Aegean Game License 1.1 (AGL-1.1): DRM-free personal play
├── LICENSES/             <- REUSE license texts
├── REUSE.toml            <- Machine-readable SPDX metadata
├── ASSETS.md             <- Asset/data manifest: what the license covers
├── COMMERCIAL.md         <- commercial licensing and support terms
├── assets/               <- approved logo, social preview & screenshots
│   ├── logo.jpg          <- model-rendered project mark
│   ├── social-preview.png <- README banner and repository preview
│   └── screenshots/      <- committed cockpit captures
├── pyproject.toml        <- build and package configuration
├── play.bat              <- 1-click interactive Windows launcher (default: Windows Cockpit)
├── voidfarer.bat         <- 1-click Windows CLI passthrough launcher
├── README.md             <- living documentation
├── .gitattributes
├── voidfarer/            <- core simulation package
│   ├── __init__.py       <- package metadata
│   ├── models.py         <- frozen dataclass DTOs and schema validators
│   ├── factions.py       <- sovereign factions, megacorps & standing tiers
│   ├── enemies.py        <- tactical enemy archetypes, abilities & generator
│   ├── galaxy.py         <- procedural star system & hyperlane generator
│   ├── demographics.py   <- world capacity, tech limits & logistic population
│   ├── engine.py         <- deterministic state machine & coordinator
│   ├── encounters.py     <- encounter facade
│   ├── fitting.py        <- ship fitting facade
│   ├── fleet_command.py  <- fleet facade
│   ├── logistics.py      <- logistics facade
│   ├── progress.py       <- progression facade
│   ├── empire.py         <- empire facade
│   ├── crew_command.py   <- crew facade
│   ├── intel.py          <- intel facade
│   ├── engineering.py    <- engineering facade
│   ├── narrative.py      <- narrative facade
│   ├── comms.py          <- comms facade
│   ├── surface_ops.py    <- surface facade
│   ├── flight.py         <- flight facade
│   ├── state_machines.py <- implicit machine registry
│   ├── reactor.py        <- reactor modes, heat, cooling & derating
│   ├── mapmods.py        <- procedural sector map modifiers
│   ├── shipmods.py       <- structural ship modification catalog
│   ├── character.py      <- commander age, skills & abilities
│   ├── archetypes.py     <- quick-start captains: skill spread, origin & starting loadout
│   ├── research.py       <- research projects & technology bonuses
│   ├── outposts.py       <- outpost catalogs & tick production
│   ├── faction_state.py  <- faction leaders, behaviors, wars & elimination
│   ├── faction_economy.py <- faction treasuries, tax base, upkeep & war burden
│   ├── faction_trade.py  <- hyperlane trade links between peaceful factions
│   ├── fleet.py          <- escort warships, formations & battle support
│   ├── navigation.py     <- multi-jump routing, void lanes & black-hole hazards
│   ├── messaging.py      <- branching quantum message trees
│   ├── crew.py           <- crew roles, recruiting & portraits
│   ├── away.py           <- away-team expeditions, injuries & crew XP
│   ├── decisions.py      <- blocking conditional events
│   ├── pirates.py        <- pirate bands & toll encounters
│   ├── smuggling.py      <- customs scans, contraband risk & patrol interdiction
│   ├── surface.py        <- landing-party operations
│   ├── weapons.py        <- weapon types & combat modifiers
│   ├── retention.py      <- relics, dynamic contracts & pilot mastery
│   ├── story.py          <- cadet academy, cipher campaign flags & endings
│   ├── upgrades.py       <- hardware upgrades catalog & drone templates
│   ├── economy.py        <- dynamic galactic economy, stockpiles & trade routes
│   ├── frontier.py       <- AI captains, depots, mercenaries & quantum messages
│   ├── exploration.py    <- derelict salvage, fuel scooping & crew drills
│   ├── megastructures.py <- restorable Dyson swarms, ring worlds & relays
│   ├── codex.py          <- discovery codex, career statistics & milestones
│   ├── inventory.py      <- item catalog, consumables & cargo manifest
│   ├── logbook.py        <- flight-log windowing that keeps galactic war news
│   ├── storage.py        <- crash-safe atomic persistence & shadow backup
│   ├── server.py         <- zero-dependency HTTP REST & cockpit server
│   ├── agent_api.py      <- action catalog scraped from the server route table
│   ├── agent_play.py     <- deterministic headless captain policy over the REST API
│   ├── cli.py            <- ANSI terminal interface & interactive REPL
│   └── static/           <- Stellaris-style command console UI
│       ├── index.html    <- semantic HUD structure & radar canvas
│       ├── style.css     <- sci-fi glassmorphism design system
│       ├── app.js        <- radar math, Web Audio synth & REST link
│       ├── celestial.js  <- procedural planet, station & ship models
│       ├── particles.js  <- pooled warp, scan & impact FX layer
│       ├── surfacemap.js <- seeded landing-site biome tile map
│       ├── favicon.svg   <- browser tab glyph
│       ├── cursor-default.svg <- themed cursor
│       ├── cursor-pointer.svg <- pointer cursor
│       └── cursor-crosshair.svg <- radar crosshair
├── tools/                <- developer proofs
│   ├── __init__.py       <- package marker
│   ├── ui_audit.py       <- layout metrics
│   ├── ui_browser.py     <- real browser review and click-map proof
│   ├── ui_inventory.py   <- cockpit inventory proof
│   ├── ai_play.py        <- headless AI campaign with mechanic coverage
│   ├── codex_sweep.py    <- plays galaxy seeds and grades every codex entry
│   ├── api_type_sweep.py  <- adversarial type sweep on every POST route
│   ├── chaos_fuzz.py     <- random-action engine fuzz with invariant checks
│   ├── endurance_check.py<- segmented long-run campaign with reload checks
│   ├── mechanics_gate.py <- Phase 4 proof vs committed baseline + invariant fuzz
│   ├── mechanics_baseline.json <- pinned families, successes, refusal budget
│   ├── mechanics_lifecycle_baseline.json <- the same pins for the 2,000-step run
│   └── fast_tests.py     <- parallel test runner (Rust shards, Python fallback)
└── tests/                <- unit & integration test suite (221 suites)
```

---

## 🚀 Quick Start & CLI Usage

VoidFarer requires only Python 3.10+ and standard library modules.

### 1. Flagship Telemetry Status
```bash
python -m voidfarer.cli status
```
Displays commander dossier, vital telemetry (hull, shields, fuel), reactor power distribution, installed modules, fleet drone count, current system coordinates, and proximity hazard alerts.

### 2. Galaxy Starmap & Celestial Radar
```bash
python -m voidfarer.cli chart
```
Prints hyperlanes, visited flags, security and every local body; each system has 7-8 worlds and a dockable station (the Sol and Betelgeuse forges carry eight).

### 3. Navigation & Spaceflight
```bash
# Enter orbit around a planet or space station
python -m voidfarer.cli orbit sol_body_1

# Initiate timed sublight or quantum in-system transit
python -m voidfarer.cli travel sol_body_2 --mode sublight
python -m voidfarer.cli travel sol_body_4 --mode quantum

# Inspect or dismiss cockpit popup events
python -m voidfarer.cli events list
python -m voidfarer.cli events dismiss evt_2_1

# Perform sensor sweep of orbiting body (earns research bounty)
python -m voidfarer.cli scan

# Hyperspace jump to an adjacent star system
python -m voidfarer.cli jump alpha_centauri

# Strip the deterministic derelict at the current body (risk/reward boarding)
python -m voidfarer.cli salvage

# Recover fuel from a star, gas giant, or ice body (adds reactor heat)
python -m voidfarer.cli scoop
```
Scans need 5 MW. Full surveys pay a bonus; salvage advances mining contracts; scoopable bodies hold 3-8 recharging taps.

### 4. Hardware Upgrades & Station Arsenal
```bash
# Inspect available hardware modules and equipped status
python -m voidfarer.cli upgrades

# Purchase and equip an upgrade module
python -m voidfarer.cli upgrades buy warp_booster_mk2
python -m voidfarer.cli upgrades buy subspace_cargo_pods
```

### 5. Autonomous Fleet & Drones
```bash
# List active fleet drones and accumulated harvest yield
python -m voidfarer.cli fleet

# Commission a new drone (mining, scout, or combat_escort)
python -m voidfarer.cli fleet buy mining sol

# Redeploy a drone to another system
python -m voidfarer.cli fleet deploy drone_mining_1 alpha_centauri

# Harvest accumulated resources and credits from fleet
python -m voidfarer.cli fleet harvest
```

### 6. Tactical Combat Maneuvers
When intercepted by hostile corsairs, syndicate marauders, or faction enforcers in low-security space:
```bash
# Tactical maneuvers
python -m voidfarer.cli combat fire             # Laser barrage (hits shields first, overflow to hull)
python -m voidfarer.cli combat drone            # Drone torpedo strike (armor-piercing; bypasses shields)
python -m voidfarer.cli combat target weapons   # Precision strike: disable enemy weapons
python -m voidfarer.cli combat target shields   # Precision strike: destabilize enemy shields
python -m voidfarer.cli combat absorb           # Overcharge deflector shield capacitors
python -m voidfarer.cli combat evade            # High-G thruster burn to dodge telegraphed attacks
python -m voidfarer.cli combat flee             # Emergency hyperspace micro-jump
```

Hostile captains use adaptive AI profiles (`aggressive`, `defensive`, `opportunist`, `adaptive`, `warlord`) that read your hull, shields and tactical combo; the telemetry line shows the next predicted maneuver.

Hostile strength scales +5% hull, shields, damage and bounty per Pilot Mastery level above 1 (capped +75%); Dreadnoughts only ambush level-4+ commanders. Evasive burns cost 3 fuel and reset the combo and streak.

### 7. Dynamic Sector Bounties & Contracts (Zeigarnik Loop)
```bash
# View active contracts, progress bars, and rewards
python -m voidfarer.cli contracts

# Claim a completed contract reward and draw a replacement (2 free swaps)
python -m voidfarer.cli contracts claim contract_explore_alpha_centauri

# Swap any active contract for a pending offer: free, no standing loss
python -m voidfarer.cli contracts swap <offer_id> <active_id>
```

### 8. Pilot Mastery & Specializations (Self-Determination)
```bash
# Display Pilot rank, XP progress, and available talent perks
python -m voidfarer.cli mastery

# Unlock specialization perk using earned Talent Points
python -m voidfarer.cli mastery unlock void_cartographer
python -m voidfarer.cli mastery unlock dreadnought_tactics
```

### 9. Ancient Precursor Relics Vault (Variable-Ratio)
```bash
# Inspect recovered alien artifacts and active passive fleet modifiers
python -m voidfarer.cli relics

# Fuse three relics of one rarity into one relic of the next tier
python -m voidfarer.cli relics fuse common
```
The cockpit forge matches it.

### 10. Expedition Jump Streaks (Loss Aversion)
```bash
# Check current jump streak and cumulative multiplier (+15% up to x2.50)
python -m voidfarer.cli streak
```

### 11. Commodity Commerce & Drydock Services
```bash
# Inspect local exchange prices
python -m voidfarer.cli market

# Buy/sell (max: affordable buy; all: whole hold); sales show P/L
python -m voidfarer.cli logistics buy fuel_cells max
python -m voidfarer.cli logistics sell titanium all

# Repair/refuel, scrub hyperlane wear, fabricate, burn hold fuel cells
python -m voidfarer.cli repair --amount 25
python -m voidfarer.cli refuel --amount 20
python -m voidfarer.cli overhaul
python -m voidfarer.cli fabricate patch_kit
python -m voidfarer.cli engineering burn_cells 2
python -m voidfarer.cli engineering distress  # stranded only: tender, 15 fuel

# Galactic economy: stockpiles, market shocks, best trade routes
python -m voidfarer.cli economy

# Inspect the cargo manifest, buy station consumables, and use them in space
python -m voidfarer.cli inventory
python -m voidfarer.cli inventory shop
python -m voidfarer.cli inventory buy nanite_repair_paste 2
python -m voidfarer.cli inventory use nanite_repair_paste
python -m voidfarer.cli inventory jettison titanium 1

# Leave a docked broker buying low and selling high while you handle other work
python -m voidfarer.cli autotrade on fuel_cells 55 85 1
python -m voidfarer.cli autotrade status
python -m voidfarer.cli autotrade off
```
The cockpit mirrors the same terminal in **SHIP → SUPPLY LOCKER**: buy at a docked station or
colony, then use the held consumable anywhere in space. The `inventory shop` subcommand lists the
same four items with their prices, effects and held counts. The ECM decoy also has its own DECOY
button in the combat card's tactics, so a hostile lock can be broken when the 8-fuel flee is out
of reach.
Auto-trade buys below its threshold or sells above it once per 3 ticks while docked, respecting cargo, credits, stock and faction pricing. Quantum auto-freight ships surplus cargo on the best net route every 6 ticks above a chosen minimum. The Commerce tab exposes both policies below the market table behind `SHOW AUTO-TRADE` and `SHOW QUANTUM FREIGHT` disclosures, so the exchange stays the primary surface.

### 12. Cadet Flight Academy (Situated Scaffolding)
```bash
# Check current tutorial milestone and curriculum progress
python -m voidfarer.cli tutorial

# Skip tutorial prompts or reset onboarding curriculum
python -m voidfarer.cli tutorial skip
python -m voidfarer.cli tutorial reset
```

### 13. The Precursor Cipher Narrative Campaign (Space Opera)
```bash
# Chapter synopsis, objectives, transmissions and moral choices
python -m voidfarer.cli story

# Resolve an episodic narrative dilemma
python -m voidfarer.cli story choose choice_vance_telemetry
```
The six-act campaign (Ghost Transmission to First Charter) keeps flags: later choices need earlier ones, locks show why, outcomes stay hidden until you decide, and the finale resolves First VoidFarer, Sentinel or Shadow Broker, shaped by your charter.

### 13b. The Hollow Between (Void Lane Traversal)
```bash
# Void drive readiness, storm risk, and charted destinations
python -m voidfarer.cli void

# Full deterministic void lane chart for this save seed
python -m voidfarer.cli void lanes

# Slip beyond a black-hole event horizon toward a lane-linked system
python -m voidfarer.cli void dive golconda

# Emergency surfacing back through the entry horizon (costs hull and shields)
python -m voidfarer.cli void emerge
```
Black holes anchor a seeded void-lane graph. Diving needs a horizon orbit, fuel and 25% shields; storms drain stability and add resonance (120 cr, 15 XP each on arrival); `void emerge` banks half, collapse loses all. `void` prints the full gamble (storm chance, per-storm losses, emerge share, collapse cost). Salvage credits, combat bounties and scoop fuel pay variable magnitude (standard 1.0x / rich 1.5x / jackpot 2.5x at stated 70/20/10 odds); whiffed shots break combo, and near-won fights/salvage grant a capped comeback.

### 14. Geopolitical Factions & Megacorporations
```bash
# View all sovereign galactic factions, ideologies, territorial HQs, and standing
python -m voidfarer.cli factions

# View galactic megacorporations, commercial specialties, and trade perks
python -m voidfarer.cli corporations

# Galactic wars: powers, fronts and captures; pledge credits to one side
python -m voidfarer.cli war list
python -m voidfarer.cli war support w_1 vanguard_syndicate 800
```

A captain cannot start or end the Coalition's wars. An envoy can petition an enemy
(`diplomacy ceasefire <faction_id>`, 500 cr only if accepted); wars end by exhaustion,
capture or bankruptcy. At standing 30, `non_aggression` blocks new Sol Coalition wars for
90 ticks; at 40, `trade_pact` lifts prices 6%; war suspends both.

### 14b. Empty-Space Vectors, NPC Traffic & Decision Cadence

Clicking empty space on the orbital radar selects a vector instead of clearing the
target: `TRANSIT & ORBIT` becomes `MOVE TO VECTOR`, a reticle and dashed course mark the
chosen position, and the same transit animation used for planets flies the ship to it. On
arrival the ship holds station in the void with no body in orbit. The anchor
(`waypoint_au`/`waypoint_angle`) persists in the save and is drawn as
`VF-FLAGSHIP (OPEN SPACE)`; the next transit is priced from that anchor, not from the star.
NPC captains are drawn on both maps (system radar and galaxy) and can be selected and hailed
from their target card.

```bash
# Default is relaxed: at most one blocking decision evaluation per 36 ticks.
# Normal is 18 ticks, frequent 6; a failed roll still consumes its window.
python -m voidfarer.cli settings decisions relaxed
python -m voidfarer.cli settings show
```

### 14c. Headless AI Play & Testable Clicks

Every mechanic is reachable without a human. `GET /api/agent/actions` publishes the
action catalog scraped from the server's own route table, `window.voidfarerClickMap()`
enumerates every cockpit control with a stable `data-testid`, and the bundled captain
plays a full campaign through the same HTTP API the UI uses. `tools/chaos_fuzz.py`
does the opposite: random legal actions (jumps, trades, salvos, encounters, crew,
power, reactor modes, outposts, escorts, mods, research) checked against declared
bounds. With
`--save-every` it also saves and reloads mid-stream: 40,000 random actions across
twenty seeds with 400 round trips produced no crashes, breaches or save drift.

A 10,000-step run plays twenty 500-step segments with a save, reload and compare
between each: 0 errors, 0 drift, 104 families (`tools/endurance_check.py`).

```bash
python tools/ai_play.py --steps 180           # human-readable mechanic coverage
python tools/ai_play.py --steps 180 --json    # machine-readable report
python tools/mechanics_gate.py                # both proofs vs the committed baseline
python tools/chaos_fuzz.py --seed 3 --seed 7 --actions 2000   # invariant fuzz
python tools/endurance_check.py --seed 3 --segment 500 --segments 20
```

The captain exercises the full mechanic surface through the same HTTP API. A 180-step run reaches 58
mechanic families, succeeds on 59 endpoints, attempts 69 and reports **zero coverage
gaps**: every POST route in `/api/agent/actions` is either exercised or listed in
`CONTEXT_ACTIONS` with a reason (lifecycle, prompt-driven or content the run cannot build). `tests/test_agent_play.py` fails if a new endpoint appears with neither, and pins a digest of the
whole exemption list so growing it is a visible change. The run is deterministic, so the gate
compares it with `tools/mechanics_baseline.json`: a lost or thinner family,
a previously successful endpoint that starts refusing, or a refusal spike beyond the pinned
allowance fails `python tools/mechanics_gate.py` even though the route was still attempted
(ADR-462); refresh it with `--write-baseline`. `--full` adds the 2,000-step lifecycle
run, two fuzz seeds and an adversarial API sweep. Story chapters are flown on the
route published in the `/api/state` snapshot, and a chapter standing in its target system is
resolved before any dock trip can carry the ship away. In the 2,000-step campaign the Act IV
void beat also dives into the Hollow Between at the Cygnus horizon and surfaces again, which
exercises the void lanes without losing the chapter orbit. It buys a repair paste
and an ECM decoy, uses the paste when hurt, and spends the decoy as a guaranteed
escape when the tank cannot pay for a flee or the burn is gone.
It also hires a marine, so a crippled, shieldless enemy can be boarded and taken as a prize.

After Act VI the same captain keeps playing: it rebuilds a devastated world (credits or
fabricated materials), probes up to three bodies for a derelict and orbits a scoopable
body when the tank is low, develops and links outposts, restores a megastructure and fuses
a relic set. It decommissions a dead escort to free its officer, sells captured prizes at a
drydock, scraps the damaged squadron once both fleet milestones bank, spends a
captain's gambit in a recalled escort's fight, and runs the reactor in economy after
the story. It also keeps the
research bench busy: whenever no project is running it starts the next available one,
finishing four projects and banking the Technologist milestone. At a fresh orbit it keeps
away teams deployed as well, launching the first unworked, staffable expedition with the
least-medalled crew in the lead and waiting for it to resolve until five missions complete
the Field Team milestone and two service medals decorate the crew. The automated quantum
lane keeps buying fresh lots and shipping until ten deliveries bank both the Quantum
Broker and Freight Baron milestones. It also commissions and staffs a
three-escort squadron for the Squadron Command and Captain Corps milestones and sweeps
three systems for the Sector Cartographer milestone. Rebuilding does not stop at one
world: it restocks relief bags at a dock and keeps restoring devastated colonies until
five rebuilt worlds and three relief deliveries bank Rebuilder and Relief Runner. It also
boards every derelict it finds (cautiously) until five hulks bank Wreck Diver, and it
keeps the escort corps staffed — releasing officers from dead hulls and recruiting at a
dock when every crew member is already committed. It scoops volatiles at every body it
passes and, when the tank is full, burns room on jumps until ten scoops bank Helium
Harvester. At a dock it drills its best specialist to rank five for the Veteran Crew
milestone, and it stakes a decisive war bond on the side ahead in any live war so a
single settlement banks Bondholder. It sets the frequent decision cadence on its first
step and resolves every prompt with its first choice, banking Decision Maker. It fights
every pirate it meets while the hull is above half, up to the five fights the Corsair's
Bane milestone counts. With a marine aboard it holds fire and chips the enemy hull with
subsystem strikes instead of lasers, so a boarding window opens and prizes are taken
rather than destroyed. Once every errand is spent it hunts the riskiest adjacent lane
the galaxy map offers, jumping into pirate havens and low-security space to bank
Warlord, and it scoops its own fuel when the tank can no longer pay for a hop so the
ship is never stranded. A smuggling run buys one contraband lot, ferries the
high-security cordon the snapshot quotes and dumps it when the scan lands; a live heat
spike is vented and the purge damage serviced at the next dock.
If any of these routes falls outside the 180-step gate, `CONTEXT_ACTIONS` says why.

Saves resume deterministically. `GameState` carries the live `random.Random` stream, so a
loaded campaign continues the same rolls rather than replaying them; trade-link volumes,
mid-fight encounters and the pre-jump `checkpoint` slot all restore exactly. An autosave
follows the slot you loaded, so keeping an early branch in `alpha` never overwrites the
campaign in `default`. `tests/test_rng_checkpoint.py`,
`tests/test_load_preserves_live_state.py`, `tests/test_save_slots_determinism.py`,
`tests/test_checkpoint_resume.py` and `tests/test_combat_save_parity.py` pin these guarantees.

Click-map: dup/missing
184 controls, 39 visible, 0 dup.
PLAYER strip. SHIP/COMMERCE
56px headers. Reactor presets; combat
(MORE TACTICS); unlocked chips (LOCKED n). Target stats
upfront, details hidden. EMPIRE/SKILLS/CREW
headlines; catalogs hidden

### 14d. Implicit State-Machine Contract

`state_machines.py` names 28 machines; `GET /api/state-machines` and
`voidfarer state-machines [--json]` expose them. `/api/encounter` and the `encounter`
command unify the four blocking encounters. Anomaly choices show `READY` or `FAILS` beside each power check,
judged against the ship's effective output (reactor mode included) rather than raw allocation.

### 15. Cosmic Calendar & Temporal Clock Controls
```bash
# Check the in-game calendar date, stardate, and active simulation tick
python -m voidfarer.cli time status

# Pause or resume the cosmic simulation clock
python -m voidfarer.cli time pause
python -m voidfarer.cli time resume

# Simulation speed (1x normal, 2x fast, 5x sub-warp, 10x hyper-warp)
python -m voidfarer.cli time speed 5

# Advance cosmic simulation by a discrete number of ticks (+1, +4, +10)
# One command may advance at most 10,000,000 ticks (about 6,800 in-game years).
python -m voidfarer.cli time step 4
```

### 16. Interactive Terminal Cockpit REPL
```bash
python -m voidfarer.cli repl
```
Inside the interactive REPL, all commands work (`status`, `chart`, `time`, `contracts`, `combat`, `story`, `void`, ...); type **`serve`** to launch the concurrent background Web HUD!

Frontier commands are also available directly:
```bash
python -m voidfarer.cli quests
python -m voidfarer.cli ai list
python -m voidfarer.cli ai hail captain_vega
python -m voidfarer.cli messages list
python -m voidfarer.cli messages send "Captain Vega" "Trade lane" "Meeting at Sol."
python -m voidfarer.cli depot status
python -m voidfarer.cli depot deposit titanium 2
python -m voidfarer.cli depot sell titanium 1
python -m voidfarer.cli land sol_body_2
python -m voidfarer.cli mercs list
python -m voidfarer.cli mercs hire merc_ironclad
python -m voidfarer.cli allies list
python -m voidfarer.cli allies form captain_sable
python -m voidfarer.cli saves list
python -m voidfarer.cli saves save slot_1
python -m voidfarer.cli saves load slot_1
```

### 17. Reactor, Map Modifiers & Ship Modifications
```bash
# Reactor thermal simulation: heat, cooling, integrity and operating doctrine
python -m voidfarer.cli reactor status
python -m voidfarer.cli reactor mode overdrive
python -m voidfarer.cli reactor vent
python -m voidfarer.cli reactor repair

# Active sector map modifiers and their economy/combat/thermal effects
python -m voidfarer.cli mapmods

# Structural refit bay: install with credits, remove for salvage value
python -m voidfarer.cli refit list
python -m voidfarer.cli refit install overcharged_core
python -m voidfarer.cli refit remove thermal

# Unified simulation telemetry report
python -m voidfarer.cli simulation
```
Reactor modes trade output against heat: `balanced`, `economy`, `overdrive`, and `silent`.
Heat above 70% derates subsystem power; critical heat damages hull and core integrity.
Sector modifiers (`ion_storm`, `nebula_drift`, `quantum_tide`, etc.) alter jump fuel,
scan yield, encounter risk, trade margins and reactor cooling. Structural refits use five
slots (`frame`, `reactor_core`, `thermal`, `drive`, `ops`) and apply explicit trade-offs.
`combat absorb` overcharges the deflector capacitors for a burst save, then needs three
other action rounds to recharge, so it can blunt a barrage but cannot tank a fight forever.

### 18. Commander, Empire, Diplomacy & Fleet Manager
```bash
python -m voidfarer.cli character status
python -m voidfarer.cli character train science
python -m voidfarer.cli character use emergency_repair

python -m voidfarer.cli research start advanced_cooling
python -m voidfarer.cli outpost list
python -m voidfarer.cli outpost build solar sol_ring_world  # needs Mastery 2 (charter)
python -m voidfarer.cli outpost module <outpost_id> laboratory
python -m voidfarer.cli outpost crew <outpost_id> <crew_id>

python -m voidfarer.cli diplomacy list
python -m voidfarer.cli fleet ships
python -m voidfarer.cli fleet buy_escort frigate
python -m voidfarer.cli route alpha_centauri
python -m voidfarer.cli navigate alpha_centauri
python -m voidfarer.cli combat stance aggressive
python -m voidfarer.cli messages tree
python -m voidfarer.cli messages choose <message_id> <choice_id>
python -m voidfarer.cli crew recruit scientist
python -m voidfarer.cli crew train <crew_id>
python -m voidfarer.cli crew shore
python -m voidfarer.cli crew station <crew_id> helm
python -m voidfarer.cli away
python -m voidfarer.cli away launch salvage_sweep
python -m voidfarer.cli away recall <mission_id>
python -m voidfarer.cli weapons install railgun
```
The commander ages and trains six skills; SHIFT+1..6 fires abilities. Research unlocks reactor, scan, combat, outpost, repair and fuel tech; outposts repay in 4-9 months, stack three modules, and at level 3 pick a specialization (Logistics adds a crew slot). Outposts link to system hubs: links +5%, hubs +8%/link. Frontier Shipyards service hull, fuel, escorts and weapons. Outposts have integrity; conquest damages them, grids/marines reduce the hit, and repairs cost credits. Wars capture fronts; pledges pay 1.5x/0.8x; escorts coordinate volleys; message trees branch. Alliances need standing 70 and cut pirate risk 28%; research pacts at 60 add 5% research. Crew morale, wages and portraits react to service; unpaid crews below morale 20 risk resignation. Medals follow three victories or five away missions (+5 morale). Away teams deploy for 5-10 ticks; surveys, salvage, xenobiology, relief and distress pay credits, research, cargo, standing and XP; failures injure specialists. Research queues; bulk orders walk prices.

### 18b. Frontier Depth: Pirates, Decisions, Freight & Surface Ops
```bash
python -m voidfarer.cli pirate
python -m voidfarer.cli customs
python -m voidfarer.cli salvage aggressive
python -m voidfarer.cli decision
python -m voidfarer.cli quantum routes
python -m voidfarer.cli quantum ship titanium 2 kepler
python -m voidfarer.cli surface
python -m voidfarer.cli contracts refresh
```
32 systems, 9 factions share the map. Pirate havens force tolls: pay, fight, evade. Customs cutters scan contraband in high-security systems: bribe, jettison, submit or flee. 35 decisions block time; relaxed cadence rolls once per 36-tick window. Quantum freight ships cargo for a fee. Landed teams choose from 13 operations: survey, core-sample, explore ruins, salvage, rest, tap geothermal heat, bio-prospect, recover a crash site, drill ice, tap magma, harvest reefs, scoop gas clouds, or deep-mine; environment-specific operations are offered only on matching worlds. Gas, ringed and ice giants accept aerostat landings for cloud scoops; lava and volcanic worlds accept shielded magma taps; rover-only operations stay off gas giants, and uninhabited landable claims show no government. The first landing on a body pays its survey reward once; returning to an already surveyed world still opens its operations but pays no second survey bonus. War captures displace civilians and leave scars.

### 18c. Post-War Reconstruction & Relief
```bash
# Spend credits to remove 20 devastation from an inhabited world under orbit
python -m voidfarer.cli reconstruct sol_body_1

# Or deliver 2 medicines + 2 hydroponics + 1 fuel cell for 40 devastation
python -m voidfarer.cli reconstruct sol_body_1 --relief

# The same actions are on the target card and POST /api/reconstruct
```
Rebuilding earns standing with the world's owner and feeds the Rebuilder / Relief Runner codex milestones. Devastated markets pay a relief premium for medicines, food, fuel and construction goods, so running supplies into a war zone is a real trade.

### 18d. Boarding & Prize Capture
```bash
# Collapse the enemy shield first, then cripple its hull below 30%
python -m voidfarer.cli combat fire

# New maneuvers: subsystem strikes, flak screen and coolant purge
python -m voidfarer.cli combat target engines
python -m voidfarer.cli combat pdc
python -m voidfarer.cli combat vent

# With an active marine aboard, send the boarding party across
python -m voidfarer.cli combat board
```
A successful boarding ends the fight and takes the crippled hull as a fleet prize: it keeps its remaining hull, half its weapon damage and 8% evasion, but pays no full bounty or salvage. A failed boarding injures the lead marine, costs crew morale, resets the tactical combo and lets the enemy counter-attack. The combat card gates `BOARD & CAPTURE` on shields down, hull below 30% and an active marine; the Privateer codex milestone tracks the first prize. A drive-manifold strike disables enemy impulse thrusters for the rest of the encounter: the hostile can no longer jink out of your firing solutions, and the DRIVES gauge reads CRIPPLED. At a drydock, `fleet sell_escort <id>` sells escorts; the Shipbreaker milestone tracks sales.

### 18e. Fleet Deployment & Patrols
```bash
# Station an escort in a system; only local ships join the flagship's battles
python -m voidfarer.cli fleet assign <escort_id> <system_id>

# See total versus local formation damage and screen evasion
python -m voidfarer.cli fleet ships
```
Remote escorts are marked `PATROL` and fight only locally. Each cuts local pirate risk up to 75%. Escorts cost 30-110 cr/month; unpaid upkeep leaves them damaged. Roles cycle SCREEN/STRIKE/SUPPORT. Crew captains add scaling role bonuses. Fleet stance trades damage for evasion. Populations scale with surface and habitability; outposts stop at their housing cap. Shared hyperlanes carry trade until war severs them; factions run treasuries, sue for peace when broke, and research raises capacity.

### 18f. Fleet Veterancy & Training
```bash
python -m voidfarer.cli fleet train <escort_id>
python -m voidfarer.cli fleet ships
```
Escorts earn XP from hits and victories. Ranks Green/Regular/Veteran/Elite/Ace (0/25/75/150/300 XP) add damage and screen evasion. Training costs 200 cr + 5 cr/XP. Cards show rank, XP and TRAIN; promotions are logged. Captains gain victory XP, scale role bonuses and share one gambit per battle.

### 19. Stellaris-Style Windows Cockpit

The Stellaris-style Windows cockpit, its panels, controls and launch options are documented in
[docs/COCKPIT.md](docs/COCKPIT.md). Radar fitting, worlds, particles, the landing tile map and the combat view are covered there.

### 20. Captain's Log & Discovery Codex
```bash
# Career statistics, discovery overview, and claimed milestone log
python -m voidfarer.cli log

# Discovery codex milestones with category filters
python -m voidfarer.cli codex

# Claim credits and pilot XP for a completed milestone
python -m voidfarer.cli codex claim first_light
```
New System Surveyor and Sector Cartographer milestones track full-system sweeps. Pacts, captains, outposts and auto-freight have milestones. Claimed contracts enter a 50-entry reward ledger.

### 21. UI Guard & Visual Audit
`.aikit/ui.json` bounds cockpit work to `voidfarer/static/**` and `voidfarer/server.py`.
Tests are the fast proof; `tools/ui_inventory.py`, `tools/ui_audit.py` and `tools/ui_browser.py` audit controls, layout and Edge rendering (ADR-041/047).
`tools/ui_audit.py --post-tutorial` skips the Cadet Academy first, so the eleven advanced terminal tabs (SKILLS through LOGBOOK) can be measured too (ADR-334); add `--mastery 3` to audit EMPIRE, CAPTAINS and DEPOT, which stay locked below Pilot Mastery 3 (ADR-336, ADR-339).

---

## 🛡️ Architecture & Resilience Guarantees

1. **Zero External Dependencies**: standard Python modules only.
2. **Power-Loss Recovery (PRINCIPLE-013)**: atomic replacement with `fsync`, `.bak` shadows and corrupt-payload quarantine.
3. **Fast Test Verification**: The full suite runs in a minute (`python -m unittest discover`).
4. **Windows Only**: Windows 10/11, batch launchers, UTF-8 console and Windows paths; no Linux/macOS branches or OS-independent claims.
5. **Realistic Mechanics & Economic Integrity**: anti-arbitrage guards, faction tariffs, cargo-volume refit gates, fuel efficiency and cockpit parity. Trade and specialty bonuses cap at 1.30x so the hull ladder matters.

<!-- aegean:brand-assets:start -->
## 🎨 Brand Assets

> **AI-Generated Brand Artwork.** The banner and logo are **AI-generated brand assets**. They are illustrative and may not literally depict every feature or the full project scope.
<!-- aegean:brand-assets:end -->

## 📜 License

Free for personal play under the Aegean Game License 1.1 (AGL-1.1); see [LICENSE](LICENSE). It is DRM-free: Licensor ships no DRM and a distributor may not add it. Streaming, modding and free mods are allowed. Commercial use, paid mods and AI training need the Aegean Commercial License 1.0 (ACL-1.0); see [COMMERCIAL.md](COMMERCIAL.md).

<!-- aegean:screenshots:start -->
## Screenshots

<a href="https://github.com/AegeanWorks/Voidfarer/commit/95cf80c"><img src="assets/screenshots/2026-11-03-menu.png" alt="Voidfarer save menu at 2026-11-03"></a>

<a href="https://github.com/AegeanWorks/Voidfarer/commit/95cf80c"><img src="assets/screenshots/2026-11-03-cockpit.png" alt="Voidfarer cockpit at 2026-11-03"></a>

*commit `95cf80c` · 2026-11-03 · viewport 1920x1080 · scripted `ui_browser` menu + cockpit; absolute-path caption fixed*
<!-- aegean:screenshots:end -->
The project declares that contract in `.aikit/project.json` as `mechanics.core` and
`mechanics.test`, so `python aikit.py check voidfarer` runs the 180-step captain as a
gate and fails when a mechanic becomes unreachable, when a family or success in
`tools/mechanics_baseline.json` regresses, or when refusals exceed the baseline budget
(ADR-462).
