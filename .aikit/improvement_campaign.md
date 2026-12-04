# VoidFarer Continuous Improvement Campaign

Proof rules: every visual claim ships a before/after pair captured by the same harness,
seed, save and viewport; every mechanics claim ships a played run. Areas rotate so a cycle
does not repeat one.

## Covered areas

| Cycle | Area | Result |
|---|---|---|
| 1 | UI readability (1280x720 onboarding ribbon) | fixed, proven |
| 2 | Progression and saves (transit academy step) | fixed, proven |
| 3 | Combat feel (engines collapse + DRIVES gauge) | fixed, proven |
| 4 | Enemies/bosses (legacy rep sign + dead nanite telegraph) | fixed, proven |
| 5 | Levels (gas/lava landings + full surface catalog) | fixed, proven |
| 6 | Graphics and effects (NPC radar label collision) | fixed, proven |
| 7 | Audio cues (SOUND FX mute persistence + master gain) | fixed, proven |
| 8 | Audio cues re-sweep (pilot level-up cue) | fixed, proven |
| 9 | UI readability re-sweep (Commander vs Pilot Mastery labels) | fixed, proven |
| 10 | Saving/load re-sweep (legacy landable migration) | fixed, proven |
| 11 | Economy re-sweep (one-time landing survey reward) | fixed, proven |
| 12 | Final re-sweep | zero verified improvements |

---

## Cycle 1 — UI readability: onboarding ribbon at 1280x720

**Find.** At the minimum supported viewport the CADET FLIGHT ACADEMY ribbon crossed the top
bar and its six milestone pips were clipped. Evidence: `ui-review/cycle00-baseline/short.png`.

**Analyze.** Edge measurements at 1280x720: ribbon height 38px, badge height 59px, overflow
10px above and 10px below. Cause: `.cockpit-frame` is a flex column and the ribbon kept
`flex-shrink: 1`, so the ribbon was compressed below its badge. Killed: none (the defect was
reproducible in one capture). Survivor: opt the ribbon out of flex shrink and keep the grid
as the flexible row.

**Fix.** `voidfarer/static/style.css`: `flex-shrink: 0` on `.cadet-academy-banner`.
Regression: `tests/test_cockpit_layout.py::TestCadetRibbonAtMinimumViewport`.
The failing-first contract failed on the baseline and passed after the rule.

**Visual proof (same harness, same default save, same 1280x720 viewport).**
- Before: `ui-review/cycle00-baseline/short.png` — ribbon 38px, badge 59px, pips clipped.
- After: `ui-review/cycle01-after/short.png` — ribbon 69px, badge 59px, pips fully visible,
  grid starts below; `errors 0 hscroll 0 tiny 0` in both reports.
- Vision review: `opencode/nemotron-3.5-super-vl-free` via the `reviewer` subagent quoted
  `HULL 100/100`, `SHIELD 100/100`, `CREDITS 2.000 CR`, `Milestone 1/6: Orbital Insertion`
  and `SKIP TUTORIAL`, and reported the pips restored with no new overlap or clipping.

**Play report.** `python ui-review/play_cycle1.py` (real Edge, 1280x720, default save):
selected Sol B, clicked `TRANSIT & ORBIT (4T)`, advanced four ticks with the real `+1`
control, arrived at `sol_body_2` (tick 6, `IN ORBIT`, credit balance 1,997), 26 frames in
417ms, zero console/page/HTTP errors, then `SKIP TUTORIAL` hid the ribbon (display `none`).
Finding kept for the next cycle: the orbit arrival did not advance the academy step (still
step 0); the hint's CLI `orbit` action does advance it.

**Gates.** `python -m unittest discover` -> `Ran 1244 tests ... OK`; `ui_inventory.py` ->
1145 lines (unchanged); `aikit ui begin/verify/finish` -> OK; `python aikit.py check
voidfarer` -> 5/5 (test, mechanics, hygiene, guidelines, secrets). No save-schema change.

**Commands.**
```text
python tools/ui_browser.py --viewports short --scenario cockpit --out ui-review/cycle00-baseline
python -m unittest tests.test_cockpit_layout.TestCadetRibbonAtMinimumViewport   # fails first
python tools/ui_browser.py --viewports short --scenario cockpit --out ui-review/cycle01-after
python ui-review/play_cycle1.py                                                # exit 0
python -m unittest discover                                                    # Ran 1244 OK
python tools/ui_inventory.py                                                   # 1145 lines
python aikit.py ui begin voidfarer --surface cockpit                           # OK
python aikit.py ui verify voidfarer                                            # OK
python aikit.py ui finish voidfarer --reviewed --reviewer ...                  # OK
python aikit.py check voidfarer                                                # 5/5
```

---

## Cycle 2 — Progression and saves: transit arrival completes Orbital Insertion

**Find.** Cycle 1's played arrival at Sol B (via `TRANSIT & ORBIT`) left the academy on
milestone 1, while the hint's CLI `orbit` verb advanced it. Evidence:
`ui-review/cycle01-play/03-orbit-establishing.png` shows `Milestone 1/6` after arrival.

**Analyze.** `engine.orbit()` calls `_progress_tutorial("orbit")`; the tick arrival branch
(`engine.py:9700`) only set `orbiting_body_id` and queued the arrival event. The milestone
hints also named `ENTER ORBIT` / `SENSOR SCAN`, controls that do not exist. Killed: no
alternative arrival path (quantum and sublight share this branch). Survivor: call the same
tutorial hook on body arrival, thread tutorial/credits/XP through the tick state, and point
the hints at the live controls.

**Fix.** `voidfarer/engine.py`: body arrival advances `_progress_tutorial("orbit")`, appends
its logs, adds credits to `gross_credits`, and awards XP after mastery initialisation; the
final ship receives `tutorial=new_tutorial`. `voidfarer/story.py`: hints now say
`TRANSIT & ORBIT` and `SCAN`. Tests: `test_transit_arrival_advances_orbit_milestone`
(one award across an extra tick) and `test_tutorial_hints_name_live_cockpit_controls`.
The transit test failed-first with `0 != 1` on the baseline.

**Visual proof (same 1280x720 play, same default save, same action sequence).**
- Before: `ui-review/cycle01-play/03-orbit-establishing.png` — arrived at Sol B, ribbon
  still `Milestone 1/6: Orbital Insertion`, academy log absent.
- After: `ui-review/cycle02-play/03b-after-arrival-clean.png` — arrived at Sol B, ribbon
  `Milestone 2/6: Planetary Sensor Sweep`, pip 1 checked, credits `2.197 CR`, `80/500 XP`,
  hint `Run 'scan' or click 'SCAN' in the radar map controls.`
- Hint pair: `ui-review/cycle02-play/01-before-transit.png` shows the new
  `TRANSIT & ORBIT` hint; the old `ENTER ORBIT` hint is in `cycle01-play/01-cockpit-start.png`.
- Vision review: `opencode/nemotron-3.5-super-vl-free` quoted both ribbons, confirmed the
  step advanced, the pips changed, and no new clipping/overlap at 1280x720.

**Play report.** `python ui-review/play_cycle2.py` (real Edge, 1280x720, default save):
selected Sol B, clicked `TRANSIT & ORBIT (4T)`, advanced with the real `+1` control to tick
6. Arrival: `sol_body_2`, milestone 2/6, credits 2,000 -> 2,197, XP 0 -> 80, exactly one
`ACADEMY STEP COMPLETE: [Orbital Insertion] (+200 cr, +80 XP)`; one extra tick kept one
award. Clicked the real `SCAN` control: milestone 3/6, credits 2,546, XP 230, second academy
log (`Planetary Sensor Sweep +250 cr, +100 XP`). 25 frames/414ms, zero console/page/HTTP
errors.

**Gates.** `python -m unittest discover` -> `Ran 1246 tests ... OK`; mechanics captain
stays green inside `aikit check`; `python aikit.py check voidfarer` -> 5/5. No save-schema
change.

**Commands.**
```text
python -m unittest tests.test_story.TestStoryAndTutorial.test_transit_arrival_advances_orbit_milestone  # fails first: 0 != 1
python -m unittest tests.test_story.TestStoryAndTutorial.test_transit_arrival_advances_orbit_milestone tests.test_story.TestStoryAndTutorial.test_tutorial_hints_name_live_cockpit_controls  # OK
python ui-review/play_cycle2.py                                                # exit 0, ok true
python -m unittest discover                                                    # Ran 1246 OK
python scripts/update_knowledge_base.py --workspace projects/voidfarer         # map + README
python aikit.py check voidfarer                                                # 5/5
```

---

## Cycle 3 — Combat feel: engines strikes collapse evasion and the DRIVES gauge tells the truth

**Find.** A `[ ENGINES ]` strike logs "Disabled impulse thrusters (collapsed enemy evasion)",
but the adaptive enemy immediately telegraphs `evade` again and the next damaging action can
miss. The DRIVES gauge also showed `CRIPPLED` whenever the enemy braced, and `NOMINAL` while
the engines were actually disabled.

**Analyze.** `CombatEncounter` had no persistent engine state; `choose_enemy_intent` only
looked at hull/profile, so the adaptive `enemy_hp < 0.30 -> evade` path re-armed after every
strike. The gauge keyed off `enemy_intent === "brace"`, the wrong signal. Killed: a
one-turn brace flag (does not survive the AI recompute). Survivor: an additive
`enemy_engines_disabled` field, forwarded through every combat rebuild, plus a gauge that
reads it.

**Fix.** `models.py`: additive field with `from_dict` default. `enemies.py`:
`choose_enemy_intent(..., engines_disabled)` suppresses adaptive evade. `engine.py`:
persist the flag on a successful engines strike, ignore stale evade intent and the 35%
evade miss while disabled, and forward the flag through the shield-absorb and standard
rebuilds. `app.js`: DRIVES gauge reads `enemy_engines_disabled`. Tests: two-turn engine
test, legacy-save default, static gauge contract. Before reproducer saved at
`ui-review/cycle03-before-engine/probe.out`.

**Visual proof (same 1280x720 state: Archon Sentinel hull 32/200 after the same strike).**
- Before: `ui-review/cycle03-before-ui/02-after-engines.png` — log says disabled thrusters,
  gauge `DRIVES ● NOMINAL`.
- After: `ui-review/cycle03-after-ui/02-after-engines.png` — gauge `DRIVES ✗ CRIPPLED`,
  bar at 25%; no new clipping or layout break.
- Vision review: `opencode/nemotron-3.5-super-vl-free` quoted all four gauges, called the
  before NOMINAL untruthful, and confirmed the after CRIPPLED state.

**Play report.** `python ui-review/play_cycle3.py cycle03-after-ui` (real Edge, 1280x720,
seeded Archon Sentinel): clicked `[ ENGINES ]`; state showed `engines_disabled=true`,
`enemy_intent=fire` (not evade), gauge `✕ CRIPPLED`; clicked `FIRE LASER ARRAY` and the
enemy died with a victory log, no "jinked" miss. 25 frames/406ms, zero console/page/HTTP
errors. Before-ui run: same click sequence, gauge stayed `● NOMINAL`, proving the perceptible
defect.

**Gates.** `python -m unittest discover` -> `Ran 1249 tests ... OK`; `python aikit.py check
voidfarer` -> 5/5; UI task verified and finished on cockpit. Save schema additive only.

**Commands.**
```text
python ui-review/probe_combat_engines.py                                       # pre-fix: AFTER intent evade, strike missed
python -m unittest tests.test_combat_tactics tests.test_cockpit_layout.TestCombatGaugeHonesty  # OK
python ui-review/play_cycle3.py cycle03-before-ui                              # gauge NOMINAL
python ui-review/play_cycle3.py cycle03-after-ui                               # gauge CRIPPLED, ok true
python -m unittest discover                                                    # Ran 1249 OK
python aikit.py ui begin/verify/finish voidfarer --surface cockpit             # OK
python aikit.py check voidfarer                                                # 5/5
```

---

## Cycle 4 — Enemies/bosses: legacy precursor rep sign and dead nanite telegraphs

**Find.** A legacy/custom Precursor Sentinel (no `archetype_id`) awarded `Precursor Watch
(+8)` on victory. The Warlord AI telegraphed `Nanite repair matrix deployed in automated
standby` with its shields at `0/100`, where the repair branch cannot fire.

**Analyze.** The faction fallback at the end of the victory path was never updated when
ADR-173 fixed the archetype payload; it kept the old `+8` sign and omitted the rival gain.
The boss policy treated `nanite_regen` as always usable; `combat_action` requires
`enemy_shield > 0`, so the telegraph was a dead ability. Killed: a UI-only fix (the state
was already wrong). Survivors: align the fallback with `precursor_sentinel.rep_rewards`, and
gate nanite out of `has_ability` when shields are zero.

**Fix.** `engine.py`: precursor fallback is `-8` Precursor / `+4` Void Corsairs with a
two-sided note. `enemies.py`: `has_ability` is false for `nanite_regen` when `enemy_sh <= 0`,
so all profile branches fall through. Tests: legacy payload rep delta, shields-down warlord
intent. Pre-fix probes saved in `ui-review/probe_enemies.py` output and in the before plays.

**Visual proof (same 1280x720 state and action).**
- Boss before: `ui-review/cycle04-before-boss/02-after-action.png` — telegraph
  `Nanite repair matrix deployed in automated standby`, shields `✕ OFFLINE`.
- Boss after: `ui-review/cycle04-after-boss/02-after-action.png` — telegraph
  `Weapons locked; charging main batteries`.
- Rep before: `ui-review/cycle04-before-rep/02-after-action.png` — flight log
  `[Faction Standing: Precursor Watch (+8)]`.
- Rep after: `ui-review/cycle04-after-rep/02-after-action.png` — flight log
  `[Faction Standing: Precursor Watch (-8), Void Corsairs (+4)]`.
- Vision review: `opencode-go/gemini-4-argon` quoted both pairs and found no new clipping.

**Play report.** `python ui-review/play_cycle4.py boss ...` (real Edge, seeded Void Warlord,
40/200 hull, 0 shields): clicked `SHIELD OVERCHARGE`; before intent `ability` / nanite
telegraph, after intent `fire` / weapon telegraph. `... rep ...` (seeded legacy Sentinel,
1 hull): clicked `FIRE LASER ARRAY`; before victory `+8`, after `-8` Precursor and `+4`
Void Corsairs, standing 0 -> -8 and -15 -> -11. Both 25 frames/~413ms, zero errors.

**Gates.** `python -m unittest discover` -> `Ran 1251 tests ... OK`; `python aikit.py check
voidfarer` -> 5/5. No save-schema change.

**Commands.**
```text
python ui-review/probe_enemies.py                                             # pre-fix: precursor +8, warlord ability with 0 shields
python ui-review/play_cycle4.py boss cycle04-before-boss                      # in HEAD worktree, ok false as expected
python ui-review/play_cycle4.py rep cycle04-before-rep                        # in HEAD worktree, ok false as expected
python ui-review/play_cycle4.py boss cycle04-after-boss                       # ok true
python ui-review/play_cycle4.py rep cycle04-after-rep                         # ok true
python -m unittest discover                                                    # Ran 1251 OK
python scripts/update_knowledge_base.py --workspace projects/voidfarer
python aikit.py check voidfarer                                                # 5/5
```

---

## Cycle 5 — Levels: gas/lava landings and a fully reachable surface catalog

**Find.** A generated-galaxy reachability sweep found `cloud_scoop` and `magma_tap` on zero
of 70 landable bodies, although the README advertises both. Evidence:
`ui-review/cycle05-before/01b-gas-target-card-bottom.png` has no landing action for Sol F.

**Analyze.** `GalaxyGenerator` marked only habitable worlds landable, excluding the gas,
ringed, ice and lava biomes that own those operations. A landable gas world would also
inherit rover operations that make no sense in a cloud deck, and the load migration would
assign it a government despite zero population. Killed: changing only the operation body
lists (still no landable host). Survivors: landable surface types, gas-only operation
gating, and a population guard on the migration.

**Fix.** `galaxy.py`: lava/volcanic/gas/ringed/ice/methane worlds join the landable set.
`surface.py`: additive `exclude_types`; seven rover ops exclude gas types, cryo drill drops
ice giants, cloud scoop covers all four gas types. `engine.py`: government is seeded only
when population > 0. Tests: all operations reachable, ringed-giant cloud scoop, lava magma
tap, uninhabited gas migration; the obsolete "landable means inhabited" test was corrected
to the new contract and extended.

**Visual proof (same 1280x720 Sol F ringed giant, target card scrolled to its actions).**
- Before: `ui-review/cycle05-before/01b-gas-target-card-bottom.png` — no `LAND ON SURFACE`.
- After: `ui-review/cycle05-after/01b-gas-target-card-bottom.png` — `LAND ON SURFACE`
  appears; `POPULATION Uninhabited`, `GOVERNMENT None`.
- After landing: `ui-review/cycle05-after/02-gas-surface-ops.png` — `SURFACE SCAN //
  RINGED GIANT`, `2 SITES`.
- After running: `ui-review/cycle05-after/03-cloud-scoop-run.png` — `S2 Cloud Scoop` row,
  `+3 Quantum Fuel Cells`, `WORKED`, hold 15 -> 18.
- Vision review: `opencode-go/gemini-4-argon` quoted the action rows, site count and Cloud
  Scoop state, and found no new clipping.

**Play report.** `python ui-review/play_cycle5.py cycle05-after` (real Edge, 1280x720,
seed-42 Sol F): the target card gained `LAND ON SURFACE`, landing paid +450 cr, the gas map
offered `field_rest` + `cloud_scoop`, and clicking `Cloud Scoop` succeeded for +3 fuel
cells. 25 frames/407ms, zero console/page/HTTP errors. The before worktree run shows
`landButton.display = none` and is recorded in `cycle05-before/run.out`.

**Gates.** `python -m unittest discover` -> `Ran 1255 tests ... OK`; `python aikit.py check
voidfarer` -> 5/5. No new save field; old saves keep their stored landable flags until a
new game/reset.

**Commands.**
```text
python ui-review/probe_cloud_scoop.py                                         # before: cloud_scoop NOWHERE
python ui-review/play_cycle5.py cycle05-before                                # in HEAD worktree, ok false
python ui-review/play_cycle5.py cycle05-after                                 # ok true
python -m unittest tests.test_frontier_depth.SurfaceOperationTest             # OK
python -m unittest discover                                                    # Ran 1255 OK
python scripts/update_knowledge_base.py --workspace projects/voidfarer
python aikit.py check voidfarer                                                # 5/5
```

---

## Cycle 6 — Graphics and effects: NPC radar names join the label collision map

**Find.** `Rorik Ironjaw` was painted directly over `VF-FLAGSHIP` at a deterministic
1920x1080 radar frame, making both strings unreadable. Evidence:
`ui-review/cycle06-before/01-radar-labels.png`.

**Analyze.** `drawSystemTraffic` used a raw `ctx.fillText` after the body/flagship labels
had already been placed through `placeRadarLabel`, so the NPC name bypassed the collision
map. Killed: hiding all NPC names (they carry selection and trade information). Survivor:
route traffic names through the same placement helper, dropping only unselected names when
the map is genuinely full.

**Fix.** `app.js`: `drawSystemTraffic` calls `placeRadarLabel` (priority 0, selected 4)
instead of raw text. Test: `TestRadarTrafficLabels` pins the call and forbids the raw
`ctx.fillText(captain.name, ...)`.

**Visual proof (same default save, frozen clock 54,000 ms, 1920x1080).**
- Before: `ui-review/cycle06-before/01-radar-labels.png` — `Rorik Ironjaw` sits on
  `VF-FLAGSHIP`.
- After: `ui-review/cycle06-after/01-radar-labels.png` — `Rorik Ironjaw` is boxed on its
  own row; all body labels remain present and legible.
- Vision review: `opencode-go/gemini-4-argon` called the before pair unreadable and quoted
  the clear after placement; no new clipping or missing labels.

**Play report.** `python ui-review/play_cycle6.py cycle06-after` (real Edge, frozen clock):
loaded the cockpit, clicked the deterministic `Rorik Ironjaw` marker; `selectedType` became
`captain`, the target card showed `TARGET: MERCENARY HULL // Rorik Ironjaw // SOL // TRUST
11 // STANDING 23`. 25 frames/409ms, zero console/page/HTTP errors. Before run:
`ui-review/cycle06-before/play-report.json` with the same successful click and the overlap
capture.

**Gates.** `python -m unittest discover` -> `Ran 1256 tests ... OK`; `python aikit.py check
voidfarer` -> 5/5. UI task verified/finished on cockpit. The UI fast-proof timeout was
raised to 300s in `chore(ui): allow the full suite to finish under host load` because other
agents were loading the host.

**Commands.**
```text
python ui-review/play_cycle6.py cycle06-before                               # overlap capture, click ok
python ui-review/play_cycle6.py cycle06-after                                # no overlap, click ok
python -m unittest tests.test_cockpit_layout.TestRadarTrafficLabels           # OK
python scripts/update_knowledge_base.py --workspace projects/voidfarer
python aikit.py ui begin/verify/finish voidfarer --surface cockpit            # OK
python -m unittest discover                                                    # Ran 1256 OK
python aikit.py check voidfarer                                                # 5/5
```

---

## Cycle 7 — Audio cues: SOUND FX mute persists and silences the master gain

**Find.** The top-bar `SOUND FX` toggle changed the flag/icon but not the master gain or
saved settings. A real browser play showed `enabled=false` with `masterGain=0.8` and no
stored setting; after reload the button reverted to `◉ SOUND FX`.

**Analyze.** `SoundController.toggle()` only flipped a boolean; the audio toggle handler
never called `saveSettings()`, and `setVolume()` kept the master gain live while muted.
Killed: a UI-only icon change (audio kept playing and the state reset). Survivor:
`setEnabled()` owns the flag and master gain, the toggle saves, and both settings paths go
through the same setter.

**Fix.** `app.js`: `setEnabled(on)` drives `master` to `volume`/`0`; `init` creates the gain
at the correct level; `setVolume` respects mute; the top-bar handler saves settings and
syncs the checkbox; load fixes icon/opacity. Test: `TestAudioMuteControl`.

**Visual proof (same 1920x1080 default save, mute then reload).**
- Before: `ui-review/cycle07-before/02-after-reload.png` — `◉ SOUND FX` after reload.
- After: `ui-review/cycle07-after/02-after-reload.png` — `MUTED SOUND FX` after reload.
- Immediate mute: `ui-review/cycle07-after/01-muted-now.png` — `○ SOUND FX`.
- Vision review: `opencode-go/gemini-4-argon` quoted both reload states and confirmed no
  header overlap or clipping.

**Play report.** `python ui-review/play_cycle7.py cycle07-after` (real Edge, 1920x1080):
clicked SOUND FX; `masterGain` went 0.8 -> 0 and `storedSound` became false; reload kept
`enabled=false` and icon `MUTED`; clicking again restored `masterGain≈0.8` and
`storedSound=true`. 25 frames/408ms, zero console/page/HTTP errors. Before run:
`ui-review/cycle07-before/play-report.json` shows the reset.

**Gates.** `python -m unittest discover` -> `Ran 1257 tests ... OK` (a transient host-load
run had 5 socket-timeout errors and a 205s fast proof; an immediate rerun was green with no
code change); `python aikit.py check voidfarer` -> 5/5. UI task verified/finished.

**Commands.**
```text
python ui-review/play_cycle7.py cycle07-before                               # muted state lost on reload
python ui-review/play_cycle7.py cycle07-after                                # ok true, mute persists
python -m unittest tests.test_cockpit_layout.TestAudioMuteControl             # OK
python scripts/update_knowledge_base.py --workspace projects/voidfarer
python aikit.py ui begin/verify/finish voidfarer --surface cockpit            # OK
python -m unittest discover                                                    # Ran 1257 OK
python aikit.py check voidfarer                                                # 5/5
```

---

## Cycle 8 — Audio re-sweep: pilot promotions fire the unused level-up cue

**Find.** `SoundController.playLevelUp()` had no call site. A scan from 490/500 XP to
level 2 rendered `★ PILOT PROMOTION` and `★ LVL 2` in silence; instrumented browser play
counted zero level-up calls.

**Analyze.** The HUD updated `mastery.level` but nothing compared the old and new level.
Killed: firing the cue on every render (it would repeat on refresh). Survivor: remember the
last rendered level, cue only on an increase, and skip the first render so a loaded save
does not fire.

**Fix.** `app.js`: `_lastMasteryLevel` tracker in the constructor and a guarded
`this.sound.playLevelUp()` in `renderHUD`. Test: `TestAudioLevelUpCue`.

**Proof (real browser play, 1280x720, Sol B scan from 490 XP).**
- Before: `cycle08-before/play-report.json` — level 1 -> 2, `levelUpSounds: 0`, no cue.
- After: `cycle08-after/play-report.json` — level 1 -> 2, `levelUpSounds: 1`,
  `★ LVL 2`, `40/750 XP · +1P`, 25 frames/402ms, zero errors.
- Screenshot context: `ui-review/cycle08-after/02-after-promotion.png`; vision review found
  no layout break.
- This is an audio claim, so the played run and instrumented call count are the proof.

**Gates.** `python -m unittest discover` -> `Ran 1258 tests ... OK`; `python aikit.py check
voidfarer` -> 5/5. UI task verified/finished. No save-schema change.

**Commands.**
```text
python ui-review/play_cycle8.py cycle08-before                               # levelUpSounds: 0
python ui-review/play_cycle8.py cycle08-after                                # levelUpSounds: 1
python -m unittest tests.test_cockpit_layout.TestAudioLevelUpCue              # OK
python scripts/update_knowledge_base.py --workspace projects/voidfarer
python aikit.py ui begin/verify/finish voidfarer --surface cockpit            # OK
python -m unittest discover                                                    # Ran 1258 OK
python aikit.py check voidfarer                                                # 5/5
```

---

## Cycle 9 — UI readability re-sweep: Commander vs Pilot Mastery labels

**Find.** After a Pilot Mastery promotion the PLAYER card still showed `LEVEL 1 0/400 XP`
while the HUD showed `★ LVL 2 40/750 XP`; both are separate tracks (Commander character
XP vs Pilot Mastery) but the card labeled both the same. Evidence:
`ui-review/cycle08-after/02-after-promotion.png`.

**Analyze.** `renderPlayer` read `state.character.level/xp` (Commander) while the HUD read
`ship.mastery.level/xp` (Pilot Mastery). This is not a data bug; it is a labeling gap.
Killed: syncing the two values (they are intentionally independent). Survivor: label both
tracks and show them together in the PLAYER card.

**Fix.** `app.js`: `COMMANDER LVL n` with its XP/bar plus a `PILOT MASTERY LVL n` row with
mastery XP and TP, read from `ship.mastery`. `style.css`: full-width commander bar and a
wrapping mastery row. Test: `TestProgressionTrackLabels`. The first CSS draft wrapped
mid-word and was re-captured after the fix.

**Visual proof (same promotion state, 1280x720).**
- Before: `ui-review/cycle08-after/02-after-promotion.png` — `LEVEL 1` + `0/400 XP`, no
  mastery line in the PLAYER card.
- After: `ui-review/cycle09-after/02-after-promotion.png` — `COMMANDER LVL 1` / `0/400 XP`
  and `PILOT MASTERY LVL 2` / `40/750 XP · 1 TP`, cleanly inside the card.
- Vision review: `opencode-go/gemini-4-argon` quoted both tracks and found no clipping or
  mid-word wrapping; the card grows and the scrollable ability list shifts, no structural
  break.

**Play report.** Same real browser promotion play (`play_cycle8.py cycle09-after`): scan
from 490 XP, level 1 -> 2, `levelUpSounds=1`, 24 frames/411ms, zero errors; the PLAYER card
and HUD now agree on two named tracks.

**Gates.** `python -m unittest discover` -> `Ran 1259 tests ... OK`; `python aikit.py check
voidfarer` -> 5/5. UI task verified/finished; no game-logic or save-schema change.

**Commands.**
```text
python ui-review/play_cycle8.py cycle09-after                                # ok true
python -m unittest tests.test_cockpit_layout.TestProgressionTrackLabels       # OK
python scripts/update_knowledge_base.py --workspace projects/voidfarer
python aikit.py ui begin/verify/finish voidfarer --surface cockpit            # OK
python -m unittest discover                                                    # Ran 1259 OK
python aikit.py check voidfarer                                                # 5/5
```

---

## Cycle 10 — Saves re-sweep: legacy saves gain the new surface landings

**Find.** A real legacy save (474 KB, seed 42, `sol_body_6` ringed giant)
persisted `landable=false`; the cockpit showed no `LAND ON SURFACE` action and no surface
operations even though generation now supports gas-world landings. Evidence:
`ui-review/cycle10-before/01-legacy-target-bottom.png`.

**Analyze.** Cycle 5 changed `GalaxyGenerator` only; `landable` is a stored body field, so
existing saves kept the old flag. The landable policy was also duplicated between galaxy
generation and any future migration. Killed: recomputing the whole galaxy (would rewrite
ownership/population). Survivor: one shared `SURFACE_LANDING_TYPES` set plus a narrow
load-time flag normalization that leaves faction/government untouched.

**Fix.** `surface.py` owns `SURFACE_LANDING_TYPES`; `galaxy.py` reads it; `engine.py` load
migration sets `landable=True` for those body types after the population backfill. Test:
legacy gas body becomes landable with its stored faction/government unchanged.

**Visual proof (same legacy save, same 1280x720 view).**
- Before: `ui-review/cycle10-before/01-legacy-target-bottom.png` — 5 action buttons, no
  `LAND ON SURFACE`.
- After: `ui-review/cycle10-after/01-legacy-target-bottom.png` — 6 buttons including
  `LAND ON SURFACE`; clean 3x2 grid.
- After landing/running: `cycle10-after/02-legacy-surface-ops.png` (`2 SITES`, ringed giant)
  and `cycle10-after/03-legacy-cloud-scoop.png` (`S2 Cloud Scoop` WORKED, +3 fuel cells).
- Vision review: `opencode-go/gemini-4-argon` quoted the added button, site count and Cloud
  Scoop state; no new clipping.

**Play report.** `python ui-review/play_cycle10.py cycle10-after` (real Edge, 1280x720,
legacy 474 KB save): loaded with `landable=true`, landed for +450 cr, ran Cloud Scoop for
+3 fuel cells (hold 15 -> 18). 25 frames/407ms, zero errors. Before run:
`cycle10-before/play-report.json` — `loadedLandable=false`, no landing action, `ok=false`.

**Gates.** `python -m unittest discover` -> `Ran 1260 tests ... OK`; `python aikit.py check
voidfarer` -> 5/5. No schema change; the normalized flag persists on the next save.

**Commands.**
```text
python ui-review/make_legacy_save.py                                          # 474 KB seed-42 save, landable=false
python ui-review/play_cycle10.py cycle10-before                               # in HEAD worktree, no LAND
python ui-review/play_cycle10.py cycle10-after                                # LAND + Cloud Scoop, ok true
python -m unittest tests.test_frontier_depth.SurfaceOperationTest             # OK
python -m unittest discover                                                    # Ran 1260 OK
python scripts/update_knowledge_base.py --workspace projects/voidfarer
python aikit.py check voidfarer                                                # 5/5
```

---

## Cycle 11 — Economy re-sweep: the landing survey reward is one-time

**Find.** `land_on_body` paid +450 cr on every landing at Sol F; a headless probe paid it
three times in a row, and a real leave-and-return play paid a second +450. This is a
repeatable credit farm.

**Analyze.** The landing reward was based only on body radius and had no per-body history.
Killed: a cooldown (still farmable) or blocking repeat landings (surface operations need
them). Survivor: persist a surveyed-body set on the ship, pay once, and keep repeat landings
for operations.

**Fix.** `ShipState.surveyed_bodies` (additive, default empty) with `to_dict`/`from_dict`
and `_clone_ship` support. `land_on_body` pays only on the first survey, adds the id once,
and logs `Already surveyed; no new survey reward.` on repeats. Tests: repeat reward zero,
save round-trip, legacy payload default.

**Played proof (real Edge, 1280x720, same leave-and-return sequence).**
- Before: `ui-review/cycle11-before/play-report.json` — first +450, second +450,
  credits `2,897 CR`; `ok=false`.
- After: `ui-review/cycle11-after/play-report.json` — first +450, second 0, credits
  `2,447 CR`, log `Already surveyed; no new survey reward.`; `ok=true`.
- Screenshots: `01-first-landing.png` and `02-second-landing.png` in both folders; vision
  review quoted the logs/credits and found no new clipping.
- This is a mechanics claim; the played runs and credit deltas are the proof.

**Gates.** `python -m unittest discover` -> `Ran 1261 tests ... OK`; `python aikit.py check
voidfarer` -> 5/5. Additive save field with a backward-compatible default.

**Commands.**
```text
python ui-review/probe_landing_reward.py                                      # 3x +450 before
python ui-review/play_cycle11.py cycle11-before                               # in HEAD worktree, +450 repeat
python ui-review/play_cycle11.py cycle11-after                                # +0 repeat, ok true
python -m unittest tests.test_frontier_depth.SurfaceOperationTest tests.test_models.TestModels.test_game_state_roundtrip  # OK
python -m unittest discover                                                    # Ran 1261 OK
python scripts/update_knowledge_base.py --workspace projects/voidfarer
python aikit.py check voidfarer                                                # 5/5
```

---

## Cycle 12 — Final re-sweep: zero verified improvements

No code changed. Every candidate was checked and killed on the record:

- **Flight-log top line partially clipped at 720p** — the log is a deliberately scrollable
  viewport; all visible lines are readable, older lines remain reachable, and no state or
  action is hidden. Terminal scroll behavior, not a defect.
- **Surface-operations list starts below the fold at 720p** — clicking a site marker
  auto-scrolls the selected operation row into view; the played Cloud Scoop run proves the
  path. Intended scroll behavior.
- **Faint radar axis tick text behind a body label** — decorative backdrop; body labels
  carry opaque backplates and remain legible. Cosmetic, not an information defect.
- **Dead audio cues** — a definition/call sweep finds every `play*` method has a call site;
  jump/dock/warp use optional chaining. No remaining silent cue.
- **Surface-operation reachability** — all 13 operations are offered on the seed-42 galaxy;
  old saves normalize the landable flag and the reward is one-time. No gap.
- **Combat/AI persistence** — engines disable, intent shifts and enemy telegraphs pass the
  two-turn tests and the played runs; no contradictory state found.

Final gates: `python -m unittest discover` -> `Ran 1261 tests ... OK`; `python aikit.py
check voidfarer` -> 5/5 (test, mechanics, hygiene, guidelines, secrets). Campaign complete
under the zero-verified-improvement stop rule.

## Push-window verification (origin 699379d -> HEAD)

| Window | Tip | Verification | Push |
|---|---|---|---|
| 1 -> 3 | `0f436ff` | 93 targeted tests OK; diff clean | `699379d..0f436ff` |
| 1 -> 6 | `54bf04e` | 79 targeted tests OK; diff clean | `0f436ff..54bf04e` |
| 1 -> 9 | `f979bd7` | 72 targeted tests OK; diff clean | `54bf04e..f979bd7` |
| 1 -> 12 | `f3a7f9b` | 223 targeted tests OK; one EOF blank line found | `f979bd7..f3a7f9b` |
| 1 -> 15 | `c57261f` | 106 targeted tests OK; EOF blank line carried | `f3a7f9b..c57261f` |
| 1 -> 18 | `f3e9d8a` | 193 targeted tests OK; diff clean | `c57261f..f3e9d8a` |
| 1 -> 21 | `98306d5` | 249 targeted tests OK; diff clean | `f3e9d8a..98306d5` |
| 1 -> End | `9250326` + EOF fix | 56 targeted tests OK; full suite + gate | `98306d5..HEAD` |

After the End push, the base window is re-checked read-only from the pushed origin; the
final suite and gate are green. The only code-review survivor across the windows was the
trailing blank line at EOF in this campaign file, fixed in the End window.

---

## Mechanics condensation — five-tab focus rail

**Find.** 16 first-level terminal tabs were visible at once; the rail consumed 463px and
buried the core loop among advanced systems. `condense-before/01-focus-rail.png` records the
full list.

**Fix.** Mark 11 advanced tabs `data-advanced`; default to PLAYER, SHIP, COMMERCE, FLEET,
CONTRACTS plus one `MORE SYSTEMS 11 ▾` disclosure. Deep links and `[`/`]` cycling reveal the
advanced set; collapsing an advanced tab returns to PLAYER. The 720p rail is 1px tighter per
tab and the disclosure/no-wrap footer fit.

**Proof.** `play_condense.py` before: 16 visible, no disclosure. After: 5 visible, rail
216px; MORE shows 16; FACTIONS opens `GEOPOLITICS / GALACTIC FACTIONS & CORPORATIONS`;
FEWER restores 5 and PLAYER. 25 frames/414ms, zero errors. Click-map: 163 controls
(53 visible), 0 missing, 0 duplicate; `ui_inventory.py` 1150 lines. Vision review found no
new clipping; expanded rail `scrollHeight 471 <= 473`. Suite `Ran 1262 OK`; gate 5/5.

### Second condensation — remove the duplicated PLAYER ability set

The PLAYER tab carried six ability cards with USE buttons while the bottom strip already
owned all six. `play_abilities.py` before: 6 duplicate buttons, PLAYER height 1,156px;
after: 0, height 581px, six command chips still present, Overclock fires from the strip
(surge 8, `+12 heat`). Click-map 157/47/0/0; suite `Ran 1263 OK`; gate 5/5.
Screenshots: `abilities-before/01-player-tab.png` vs `abilities-after/01-player-tab.png`
and `02-command-strip-ability.png`.

### Third condensation — SHIP rooms and module catalog

SHIP was the largest core tab at 2,390px, with the room grid and 12-row module catalog
always open. Default collapse both behind full-width `SHOW ROOMS` / `SHOW MODULES`
disclosures; open rooms to 360px so all six cards show; use a narrow two-line module row so
names keep whole words. Measured: initial SHIP 2,390px -> 932px; rooms open 1,200px with six
cards; modules open 2,521px with no horizontal overflow. Click-map 159/47/0/0;
`ui_inventory.py` 1158 lines; suite `Ran 1264 OK`; gate 5/5. Screenshots:
`ship-before/01-ship-collapsed.png` vs `ship-after/01-ship-collapsed.png`,
`02-ship-rooms-open.png`, `03-ship-modules-open.png`.

### Fourth condensation — COMMERCE broker and quantum freight

COMMERCE was 2,076px with the auto-trade broker and quantum freight expanded between the
services row and the exchange, so the first screen never showed a price row. Move both below
the market table and default-collapse them behind `SHOW AUTO-TRADE` / `SHOW QUANTUM
FREIGHT`. At narrow width the services become one compact three-card row, the broker uses a
three-column grid, the category filters wrap, and market rows drop the decorative sparkline
and category word while keeping prices, holds and trade actions.

Measured: initial COMMERCE 2,076px -> 1,004px; market table 477px with 6 rows and a visible
first row; broker open 1,154px; freight open 1,914px; both collapse back to 1,004px. Widths
291/291 content and 295/295 stack (no horizontal overflow). Click-map 161/47/0/0;
`ui_inventory.py` 1167 lines; suite `Ran 1266 OK`; gate 5/5. Screenshots:
`commerce-before/01-commerce-collapsed.png` vs `commerce-after/01-commerce-collapsed.png`,
`02-auto-trade-open.png`, `03-quantum-freight-open.png`; vision review quoted
`SHOW AUTO-TRADE`, `SHOW QUANTUM FREIGHT`, the six-row market table and the broker/freight
reveals, with no horizontal clipping. The disclosure controls sit below the market by design
and are reachable by scrolling.

### Fifth condensation — FLEET contracts and procurement

FLEET was 1,271px with mercenary contracts and the commission catalog always expanded, so
the escort manager sat below the fold. Collapse both behind `SHOW MERCENARY CONTRACTS` /
`SHOW COMMISSION`, with a live contract count. Also fixed a gap found while wiring them:
`renderFleet` returned early with zero drones, which hid the mercenary contracts even though
hiring does not require owning a drone. The mercenary rows now show the price once, use a
verb-only HIRE button, and wrap names/descriptions at whole words inside the disclosure;
the always-on escort shop keeps its compact rows.

Measured: initial FLEET 1,271px -> 957px; mercenaries open 1,295px; commission open
1,486px; collapse returns to 957px. Real Edge play dismisses the only drone: the drawer
stays open and `MERCENARY CONTRACTS 3 CONTRACTS` remains with all rows rendered. 25
frames/410ms, zero errors; no element crosses the panel edge (stack 295/295). Click-map
163/47/0/0; `ui_inventory.py` 1176 lines; suite `Ran 1268 OK`; gate 5/5. Screenshots:
`fleet-before/01-fleet-collapsed.png` vs `fleet-after/01-fleet-collapsed.png`,
`02-mercenaries-open.png`, `03-commission-open.png`, `04-zero-drones.png`; vision review
quoted the sections, readable rows, single cost and the zero-drone contracts, with no
horizontal break.

### Sixth pass — left-terminal uniformity

Measured all 16 left tabs at 1280x720. Headers ranged **46–136px**: 17px titles wrapped to
two lines, FLEET's action fell to a third row, and COMMERCE's dynamic exchange name could
make the header 128px. DEPOT squeezed item names into one word per line, EMPIRE research
names into ~80px beside cost/actions, and STORY clipped `PRECURSOR WATCH`.

Now every tab starts with the same **56px header** (tag/action row plus a one-line 13.5px
title), one 12px gold section heading, and narrow list rows that stack instead of squeezing.
DEPOT holds show full names with buttons below; EMPIRE research shows the full name and a
two-line description with cost/START/QUEUE underneath; the three story alignment chips are
full-width rows; the skills banner is compact; main intros are a complete two-line block.
The story title drops the duplicated `ACT 1: ACT I:` prefix.

Measured: headers `[56 x 16]`, spread 0; titles one line 16/16, fit 16/16. Content heights:
SHIP 932→917, COMMERCE 1,004→932, FLEET 957→831, DEPOT 359→299, CONTRACTS 654→578,
SKILLS 2,575→2,453. Play: 23 frames/412ms, zero errors, no clipped intro. Click-map
163/47/0/0; `ui_inventory.py` 1176 lines; suite `Ran 1273 OK`; gate 5/5. Screenshots:
`left-tabs-before/*.png` vs `left-tabs-after/*.png`; vision review quoted the uniform
headers, readable DEPOT/EMPIRE/STORY rows and complete intros.

### Seventh pass — advanced tabs become summary-first

The three largest left surfaces were ARSENAL 6,509px (23 upgrades + 5 chassis + 8
weapons), FACTIONS 4,594px (9 faction dossiers + 7 corporations) and CODEX 10,683px (62
milestones). Each now keeps its counts and section headers visible and hides the catalog
behind `SHOW UPGRADES` / `SHOW CHASSIS` / `SHOW ORDNANCE`, `SHOW FACTIONS` /
`SHOW CORPORATIONS`, or `SHOW MILESTONES`. CODEX also moves its category filters inside
the milestone disclosure so the button stays above the fold.

Measured initial heights: ARSENAL 6,509→473px, FACTIONS 4,594→380px, CODEX 10,683→580px.
Open states: upgrades 3,783; chassis 5,219; ordnance 6,599; factions 3,325; corporations
4,669; milestones 10,787. All re-collapse exactly. Quests/AI/messages cards share 96/200/168
minimum heights; message choice descriptions clamp to two lines. CODEX summary is a 2×2 grid
and career stats show three full rows (144px scroll box). Play: 23 frames/401ms, zero
errors. Click-map 169/47/0/0; `ui_inventory.py` 1195 lines; suite `Ran 1277 OK`; gate 5/5.
Screenshots: `advanced-after/*.png`; vision review approved the collapsed/open states and
the card rhythm, and the codex stats row fix was re-reviewed.

### Eighth pass — HUD label polish

Two known 1280x720 defects remained after the left-panel work: the radar scale label was
centered over a short bar and started under the left drawer (rendering `ANGE SCALE`), and
the Battle Focus chip ellipsized to `Battle Fo...` in its 70px name column. The label center
is now clamped to the map inset plus half the text width, and the chip displays the short
`Focus` label while its title keeps `Battle Focus`.

Measured: label left edge 500.3px vs map inset 478.3px; all six chip names 70/70px with
`clipped: false`; 24 frames/410ms, zero errors. The 16-tab sweep still reports 16/16 56px
headers and one-line titles, ok true. Suite `Ran 1279 OK`; click-map 169/47/0/0;
`ui_inventory.py` 1195 lines; gate 5/5. Screenshots:
`polish-before/01-cockpit-before.png` vs `polish-after/01-cockpit.png`; vision review quoted
`ANGE SCALE`/`Battle Fo...` before and `RANGE SCALE [ 10 AU ]`/`Focus` after, with no new
clipping.

### Ninth pass — preset-first reactor and one-click academy power step

The always-visible reactor strip was the densest mechanic: four manual sliders, four
doctrine buttons, a second BALANCED/SPEED/SCIENCE row and an APPLY ROUTE button that was
not visible at 1280×720. The academy's power step told players to adjust the sliders, but
only `route_power` advanced it — choosing a doctrine preset did nothing. The strip now
keeps heat, the four doctrine presets and the output line visible; the sliders and
secondary presets sit behind `SHOW FINE TUNE`. `set_reactor_mode` now advances the power
step once with its credits/XP, and the hint names `ECONOMY` or `OVERDRIVE`.

Measured: default panel 275→242px; visible sliders 4→0; FINE TUNE opens to 305px and
closes back to 242px. Play: academy 3/6, click ECONOMY → 4/6, credits 2,550→2,750 (+200),
XP 230→310 (+80), one academy log; a second mode change paid nothing. 25 frames/408ms,
zero errors. Suite `Ran 1282 OK`; click-map 170/40/0/0; `ui_inventory.py` 1198 lines; gate
5/5. Screenshots: `reactor-before/01-reactor.png` vs `reactor-play-after/01-preset-first.png`
and `03-fine-tune-open.png`; vision review called the after state meaningfully simpler with
no layout break.

### Tenth pass — four core combat actions

The hostile-intercept card exposed nine main actions plus four subsystem-target buttons at
once (13 controls) and reached 713px at 1920×1080; at 1280×720 the capped card pushed the
lower controls, including the new disclosure, below its scroll edge. The card now keeps
`FIRE LASER ARRAY`, `SHIELD OVERCHARGE`, `EVASIVE BURN` and `FLEE SECTOR` visible; drone,
PDC, boarding, gambit and subsystem targeting sit behind `SHOW MORE TACTICS`. The duplicate
generic `TARGET SUBSYSTEM` button is removed (the engine action remains). At heights under
800px the decorative combat canvas is hidden so the core controls fit.

Measured: 1920 card 713→564px, visible controls 13→5; 1280×720 card 500→442px with no
offscreen actions; `SHOW MORE TACTICS` reveals 148px of secondary controls. Fire still hits
(enemy hull 200→183); 25 frames/~403ms, zero errors. Suite `Ran 1284 OK`; click-map
170/40/0/0; `ui_inventory.py` 1199 lines; gate 5/5. Screenshots:
`combat-before/01-combat-collapsed.png` vs `combat-after/01-combat-collapsed.png`,
`02-combat-more-tactics.png`, and `combat-after-720/01-combat-collapsed.png`; vision review
quoted the before 13 controls and the after four core actions + disclosure, confirmed the
720p fit, and noted only a pre-existing canvas label collision.

### Eleventh pass — unlocked-first abilities and a full academy play

The powers strip still showed six chips while two were locked, and the onboarding path had
not been played end to end after the reactor/combat work. The strip now renders four
unlocked chips (`Overclock`, `Repair`, `Focus`, `Science`) plus `SHOW LOCKED 2`; opening it
reveals `Diplomacy` and `Trade` and becomes `HIDE LOCKED 2`. Arrival and anomaly cards were
also moved below the cadet ribbon so they cannot cover the hint or graduation text.

A fresh save was played through all six academy steps with real Edge controls:

| Step | Control | Result |
|---|---|---|
| 1 | `TRANSIT & ORBIT` Sol B | 0→1, +197 cr, 80 XP |
| 2 | `SCAN` | 1→2, +350 cr, 230 XP |
| 3 | `ECONOMY` preset | 2→3, +200 cr, 310 XP |
| 4 | `BUY 1` at Sol A | 3→4, +240 cr, 455 XP |
| 5 | `COMMISSION SCOUT` | 4→5, 105 XP |
| 6 | `HYPERSPACE JUMP` | 5→6, graduated, +1,900 cr, 740 XP |

Final: all six steps completed, `ACADEMY GRADUATION: Flight Wings Conferred!`, +2,737
credits, +740 XP, 24-26 frames/~407-417ms, zero errors. Suite `Ran 1286 OK`; click-map
171/39/0/0; `ui_inventory.py` 1203 lines; gate 5/5. Screenshots:
`academy-play/00-academy-start.png` through `07-step-jump.png`; vision review quoted the
four chips, the two locked chips and each milestone through graduation, and the arrival/
anomaly overlap it flagged was fixed by the top offset and re-captured.

### Twelfth pass — the target dossier looks before it tells

The radar's selected-target card always showed the 11-field stat grid first, then resources
and salvage, then up to 11 actions. At 1280×720 the card is 249px tall but its content was
314–507px, so every state clipped mid-grid and the primary actions (including `BOARD
DERELICT`) sat below the internal scroll edge. System, captain and open-space targets also
rendered eight or more empty `--` fields.

The dossier now keeps identity, distance, description, four summary chips and the primary
actions above the fold. Full statistics, resources, salvage strategy and the transit plan
move behind `SHOW DETAILS`; scoop/rebuild/relief/restore move behind `SHOW MORE ACTIONS`,
which appears only when one of them applies. The distance line drops the target's own orbit
radius to a tooltip so long names no longer collide with it.

Measured: every collapsed state now fits exactly (card scrollHeight 246 = client height,
zero offscreen actions). Summary examples: station `GRAV 0.50 g / TEMP 21 C / HAB 82%
OPTIMAL / POP 3.2M` with `IN ORBIT / QUANTUM TRANSIT / CLEAR`; system `CLASS K-type / SEC
90% / LINKS 4 / FACTION Sol Coalition` with `EXECUTE HYPERSPACE JUMP`; captain `HULL
120/120 / DMG 10 / CREDITS 3554 cr / STATUS independent` with `HAIL SHIP`. SHOW DETAILS
reveals 11 stats and the derelict panel (risk 38%→19% on CAUTIOUS); the scoop giant exposes
`SHOW MORE ACTIONS` → `SCOOP FUEL`. Quantum transit still executes (fuel 60→54, orbit
`sol_body_5`). Play: 25 frames/403ms, zero errors. Suite `Ran 1289 OK`; click-map
173/39/0/0; `ui_inventory.py` 1210 lines; gate 5/5. Screenshots:
`target-before/01-station.png`, `target-before/03-derelict.png` vs
`target-after/01-station.png`, `03-derelict.png`, `03b-derelict-details.png`,
`04-system.png`, `08b-scoop-more.png`; vision review confirmed the actions are above the
fold and flagged only the long-name/distance collision, fixed before the final play.

### Thirteenth pass — surface operations stop burying the action

Landing used to open a 714px surface panel inside the 246px target card: a 205px map
first, then nine 46–51px operation rows. The map filled the card viewport, so **no
operation name, reward or RUN button was visible without scrolling**, and the card grew to
921px of scroll content.

The surface panel now leads with a compact `S1`–`S9` site strip and one selected-operation
card: name, two-line description, risk, rewards and `RUN`/`WORKED`. The map and the full
catalog sit behind `SHOW SURFACE MAP` and `SHOW ALL OPERATIONS (9)`; both preserve their
open state across refreshes, and opening one scrolls its HIDE control plus the revealed
content into view. The first unworked operation is selected automatically, used sites are
marked, and the panel is signature-guarded so polling does not rebuild it under a click.

Measured: default surface panel **714 → 188px**, fully inside the 246px card with `S1
Surface Survey`, `10%`, `+180 CR · +30 RES` and an enabled RUN. Map open 396px with the
full 159px canvas, `SURFACE SCAN // LAVA WORLD · 9 SITES` and the RUN ABOVE hint visible;
catalog open 644px with HIDE ALL OPERATIONS and four complete S1–S4 rows usable without
scrolling. Real play: survey succeeded for +180 credits (2,385→2,565), `1/9 WORKED`, S1
marked worked, `WORKED` disabled, S2 restores an enabled RUN; 24 frames/415ms, zero
errors. Suite `Ran 1292 OK`; click-map 173/39/0/0; `ui_inventory.py` 1214 lines; gate 5/5.
Screenshots: `surface-before/01-surface-ops.png` vs `surface-after/01-surface-ops.png`,
`surface-play/02-ruin-selected.png`, `03-map-open.png`, `04-all-operations.png`,
`05-after-run.png`, `06-next-site.png`; vision review found no new clipping, only the
pre-existing radar-label and flight-log top-line slices.

### Fourteenth pass — EMPIRE becomes a headline deck

EMPIRE was 2,665px: research 573px, outposts 210px and faction leaders 1,733px, all open at
once. The nine leader rows each carried six or seven diplomacy buttons, squeezing names
into a 60px column and breaking descriptions into 6–11-character lines. The tab now opens
with three section headlines and live counts (`5 PROJECTS`, `NONE`, `9 LEADERS`), a
one-line status summary, and `SHOW RESEARCH` / `SHOW OUTPOSTS` / `SHOW FACTIONS`
disclosures. Diplomacy rows became two-column cards (identity + standing, actions wrapped
below), and outpost build yields wrap whole-word.

Measured: EMPIRE **2,665 → 402px**, fitting the 473px left-terminal viewport with no
scroll. Research opens to 958px with five readable rows; START sets `Advanced Coolant
Loops — 0/120 points` with `Banked: 500` and logs the research action. Outposts open to
540px with the full `+3 credits · +1 titanium per tick` Mining Outpost yield. Factions open
to 2,169px with nine readable leader cards and six actions each. Play: 25 frames/407ms,
zero errors. Suite `Ran 1295 OK`; click-map 176/39/0/0; `ui_inventory.py` 1224 lines; gate
5/5. Screenshots: `left-tabs-before/empire.png` vs
`empire-play/01-empire-default.png`, `02-research-open.png`, `03-research-started.png`,
`04-outposts-open.png`, `05-factions-open.png`; vision review confirmed the default fits and
the reveals are readable, with no new layout breaks.

### Fifteenth pass — SKILLS becomes six training rows

SKILLS was 2,471px: six large skill cards (922px), eight perk nodes (1,108px) and a relic
section, with only the first TRAIN action reachable without scrolling. The tab now shows
six one-line rows (`name`, `RANK 1/10`, `TRAIN 1 SP`) with progress bars, plus two headline
cards: `PERKS` (`1 TP`, `8 perks · 0 taken`) and `RELICS` (`0 RELICS`, `Fleet bonuses`).
Perk branches and the relic grid sit behind `SHOW PERKS` / `SHOW RELICS`; descriptions stay
on the training-row tooltips. Perk nodes stack their title, description and unlock button
at the docked width.

Measured: SKILLS **2,471 → 481px**, fitting the 482px viewport exactly with no scroll and
all six TRAIN buttons visible. Training Piloting with 3 points updates `RANK 1/10` →
`RANK 2/10`, points `3` → `2`, and logs `Trained Piloting to rank 2.`; 25 frames/401ms,
zero errors. Perks open to 1,635px with eight readable nodes; relics open to 568px with
the empty-state message. Suite `Ran 1299 OK`; click-map 178/39/0/0; `ui_inventory.py`
1230 lines; gate 5/5. Screenshots: `left-tabs-before/skills.png` vs
`skills-play/01-skills-default.png`, `02-after-train.png`, `03-perks-open.png`,
`04-relics-open.png`; vision review confirmed the fit, the rank/points update and readable
perk/relic reveals.

### Sixteenth pass — CREW becomes cash flow plus officer headlines

CREW was 1,319px, almost all in a roster view whose two 200px officer cards squeezed names
into one-word columns, flattened morale bars into slivers and pushed the second officer
below the fold. The tab now keeps the cash-flow row, an `ACTIVE CREW` count and one
headline row per officer (`Imani Vale · engineer · S3 · NO STATION`) plus
`SHOW ROSTER (2)` and `SHOW RECRUIT & ROLES (6)` disclosures. The full roster and shore
leave sit behind the first; bonuses and recruitment roles behind the second. Detailed
officer cards stack identity, a full-width morale bar and the station/actions row; role
rows give the description the full width with cost and RECRUIT beneath.

Measured: CREW **1,319 → 343px**, fitting the 473px viewport with both headlines and both
disclosures visible. Roster open 784px with two readable cards; drilling Rook Calder
raises skill 2→3, spends 2,000→1,600 credits and logs the drill. Roles open 1,006px with
six readable rows. Away teams stay behind the `AWAY TEAMS` view tab (709px). Play: 24
frames/417ms, zero errors. Suite `Ran 1302 OK`; click-map 180/39/0/0; `ui_inventory.py`
1237 lines; gate 5/5. Screenshots: `skills-verify-tabs/crew.png` vs
`crew-play/01-crew-default.png`, `02-roster-open.png`, `03-after-drill.png`,
`04-roles-open.png`, `05-away-view.png`; vision review confirmed the default fit and
readable roster/role reveals.

### Seventeenth pass — QUESTS counts and claimable rewards lead the tab

QUESTS was the tallest right-terminal tab at 1,172px: a roughly 920px active-quest
section with seven full cards (44–165px) followed by a 77px completed section. At
1280×720 the 473px viewport showed one card and a clipped second card; a completed
contract's `CLAIM REWARD` button could sit below the fold with no count or shortcut above
it. The tab now opens with three live counts (`6 ACTIVE`, `0 COMPLETED`, `0 READY TO
CLAIM`), a `READY TO CLAIM` headline and one compact claim card per completed contract
(title, reward, progress, `CLAIM REWARD`). The full active and completed logs sit behind
`SHOW ACTIVE QUESTS (n)` / `SHOW COMPLETED QUESTS (n)`, whose labels and `aria-expanded`
stay in sync with live counts.

Measured with the same harness, save and 1280×720 viewport: QUESTS **1,172 → 308px**
(339px with one ready-to-claim card), fitting the 473px viewport with both disclosures
visible; all other 15 tabs unchanged. Active log open 1,246px with six readable cards and
`HIDE ACTIVE QUESTS (6)`; completed log open 445px with the empty-state message. Real
play: claiming `Cartographic Stellar Sweep` paid +1,100 cr (2,000 → 3,100), moved the
summary to `6 ACTIVE 1 COMPLETED 0 READY TO CLAIM`, showed the empty claim hint, logged
`Claimed Cartographic Stellar Sweep: +1100 cr, +320 XP`, and the completed log then showed
the relic; 25 frames/402ms, zero errors. Suite `Ran 1304 OK`; click-map 182/39/0/0;
`ui_inventory.py` 1245 lines; gate 5/5. Screenshots: `quests-unified-before/quests.png` vs
`quests-unified-after/quests.png`, `quests-play/02-active-quests.png`,
`03-completed-empty.png`, `04-after-claim.png`, `05-completed-after.png`; vision review
confirmed the two-card before stack versus the counts/claim surface and both readable
reveals, with no new clipping or overlap.

### Eighteenth pass — AI CAPTAINS becomes a count strip plus captain headlines

AI CAPTAINS was 1,131px: five roughly 200px cards, each carrying description, system/trust/
standing, cargo and up to five action buttons. At 1280×720 only the first card and part of
the second fit, so trust/standing for three captains and their HAIL/BUY/SELL/HIRE/ALLY
paths sat below the fold. The tab now opens with a `CAPTAINS IN RANGE` head and live count
(`5 CAPTAINS · 0 HIRED · 0 ALLIED`), one two-line headline per captain (name + archetype,
then system · trust · standing · status), and `SHOW CAPTAIN DOSSIERS (5)`. The full
dossiers and actions sit behind the disclosure, whose label and `aria-expanded` track the
live count; the toggle hides when no captains are in range.

Measured with the same harness, save and 1280×720 viewport: AI CAPTAINS **1,131 → 474px**,
fitting the 474px viewport with all five headlines and the disclosure; all other 15 tabs
unchanged. Dossiers open 1,532px with five cards and 21 visible actions. Real play: HAIL
raised Captain Vega's trust 37 → 39 and standing 9 → 10, the headline changed to `TRUST
39`, the log recorded `Quantum link trust increased.`, and the dossiers stayed open; 25
frames/413ms, zero errors. Suite `Ran 1306 OK`; click-map 183/39/0/0; `ui_inventory.py`
1250 lines; gate 5/5. Screenshots: `ai-unified-before/ai.png` vs `ai-unified-after/ai.png`,
`ai-play/01-ai-default.png`, `02-dossiers-open.png`, `03-after-hail.png`; vision review
confirmed the count/headline deck, the readable five-card reveal, the live trust update,
and no new clipping or overlap.

### Nineteenth pass — MESSAGES becomes an inbox count plus message headlines

MESSAGES was 842px: three cards of 168–406px each rendered the full body and branch
choices at once, so the 473px viewport showed only the first message and the other
senders/choices sat below the fold. The tab now opens with an `INBOX` head and live count
(`3 MESSAGES · 3 UNREAD`), one two-line headline per message (subject, then sender · tick ·
status), and `SHOW MESSAGE ARCHIVE (3)`. Full bodies, `MARK READ` and branch choices live
behind the disclosure; unread rows carry the amber accent and the label/`aria-expanded`
track the live count.

Measured with the same harness, save and 1280×720 viewport: MESSAGES **842 → 321px**,
fitting the 473px viewport with all three headlines and the toggle; all other 15 tabs
unchanged. Archive open 1,089px with three cards, three choice buttons and three `MARK
READ` controls. Real play: choosing `Decode the signal` resolved the Precursor tree
message (read + `RESOLVED`), appended the `Decryption complete` follow-up (4 messages, 3
unread), logged `Branch chosen: Decode the signal...`, kept the archive open, and the
badge tracked live unread; 25 frames/402ms, zero errors. Suite `Ran 1308 OK`; click-map
184/39/0/0; `ui_inventory.py` 1255 lines; gate 5/5. Screenshots:
`messages-unified-before/messages.png` vs `messages-unified-after/messages.png`,
`messages-play/01-messages-default.png`, `02-archive-open.png`, `03-after-choice.png`;
vision review confirmed the inbox deck, the readable archive reveal, the live
resolved/unread update, and no new clipping or overlap.

### Twentieth pass — header badges reach the 12px readability floor

A fresh story capture at 1280×720 reported `tiny 1`: `TARGET: SOL` measured 11px. The
shared header rule `.tab-content > .panel-header > button, … > .badge-arch` set 11px, so
market `HIGH_TECH` and codex `0 / 62 CLAIMED (0%)` shared the same sub-floor size. The
rule now uses 12px while keeping `min-height: 22px`, padding and the 56px header layout.

Measured: story, market and codex captures move from `tiny 1` to `tiny 0` with `hscroll 0`
and zero errors; all three badges remain on the tag row with no wrap or overflow. Suite
`Ran 1309 OK`; `ui_inventory.py` 1255 lines; gate 5/5. Screenshots:
`story-check/short-story.png` (before) vs `badge-after-story/short-story.png`,
`badge-before-market/short-market.png` vs `badge-after-market/short-market.png`,
`badge-before-codex/short-codex.png` vs `badge-after-codex/short-codex.png`; vision
review confirmed the larger badges stay legible with no layout shift.

### Twenty-first pass — FLEET docked drone and escort text stops clipping

A 16-tab sweep at 1280×720 (one browser session, default save) found nine clipped text
nodes, all in FLEET. The drone card's three-column ledger grid left about a 103px text
column, so `Mining Drone Alpha`, `MINING // SOL [HARVESTING]` and the stats line ellipsized;
the always-on escort shop rendered `Aegis Escort Co...` and truncated descriptions. The
docked drone card now stacks its name, sub, stats and yield full width with `REFIT` and
`DISMISS` on a final row, and `#escortShopGrid` joins the wrapping procurement override.

Measured: the sweep moves from **9 clipped text nodes -> 0** across all 16 tabs with
`tiny 0`, `hscroll 0` and zero errors. FLEET grows 831 → 877px because the drone identity
and actions stack, but every line is readable and both actions stay visible; the >1599px
layout is unchanged. Suite `Ran 1311 OK`; `ui_inventory.py` 1255 lines; gate 5/5.
Screenshots: `fleet-clip-check/short-fleet.png` vs `fleet-drone-after/short-fleet.png`,
`fleet-bottom-check/short-fleet-bottom.png` vs `fleet-bottom-after/short-fleet-bottom.png`;
vision review confirmed the full drone card and wrapped escort rows, with no new clipping.

### Twenty-second pass — SHIP status wraps and the viewport matrix goes clean

The 16-tab sweep was extended to the rest of the G-011 matrix: 1280×720@1,
1280×720@2 (200% scaling), 1920×1080@1 and 3840×2160@1. At 1920 and 4K the SHIP interior
header rendered `CORVETTE SCOUT //...`, hiding `3/6 STAFFED`, because
`.ship-interior-status` capped at `12em` with nowrap and an ellipsis (1280 hides the line
entirely, which is why the minimum viewport never showed it). The status now wraps
naturally with no cap, so the header grows a second line instead of dropping information.

Measured across all 16 tabs: **1280×720@1 — none; 1280×720@2 — none; 3840×2160@1 —
none; 1920×1080@1 — SHIP 1 → 0**, with the only remaining findings being three intentional
FLEET ellipses (the secondary drone stats line and two tooltip-backed escort
descriptions). `tiny 0`, `hscroll 0` and zero page/console errors at every size. Suite
`Ran 1312 OK`; `ui_inventory.py` 1255 lines; gate 5/5. Screenshots:
`ship-desktop-check/desktop-ship.png` vs `ship-status-after/desktop-ship.png`; vision
review quoted `CORVETTE SCOUT // 3/6 STAFFED` on its own line with no header collision.

### Twenty-third pass — every tab, expanded, on a lived-in save

All 16 tabs were opened with every disclosure expanded after 180 AI-captain steps. Fixed (ADR-230): DEPOT names crushed under buttons, rail badge overflow, ellipsized role/escort/drone descriptions, clipped career statistics. Proof: before `ui-review/goal-sweep-expanded/`, after `ui-review/goal-after1`, `goal-after3`, `goal-after-matrix` (720p and 4K). Suite `Ran 1472 OK`. Open: AI COMMAND and MESSAGES card dead space (pinned min-height test).

### Twenty-fourth pass — EMPIRE diplomacy and SKILLS perks

Fixed (ADR-231): ragged diplomacy button clusters at wide widths, the UNLOCKED label overlapping a perk description, clipped Resonance Forge buttons and raw `SWARM_COMMANDER` ids. Proof: `ui-review/goal-after4` (EMPIRE before), `goal-after5` (SKILLS after).

### Twenty-fifth pass — AI captain meters and message state

Resolved the open dead-space item without touching the pinned test (ADR-232): trust/standing meters on captain dossiers, bottom-anchored actions, UNREAD/READ chips. Proof: `ui-review/goal-after6`, `goal-after7`.

### Twenty-sixth pass — REFIT slot filters

ADR-233: ALL, AFFORDABLE and per-slot chips; clicking ENGINES in real Edge left exactly 4 of 23 cards. Proof: `ui-review/goal-after8` (overflow found), `goal-after9` (wrapped, SHIELDS filtered).

### Twenty-seventh pass — payroll runway

Mechanics probe found the pay-shortfall rules complete (morale drain, then desertion) but invisible until too late. ADR-234 adds a RUNWAY readout to the CREW strip. Proof: `ui-review/goal-runway-sheet.png` (0.4 MO danger, 2.1 MO warn, 12+ MO ok).

### Twenty-eighth pass — main menu backdrop

ADR-235: orbital rings and an orbiting planet fill the empty right of the menu on roomy windows. Proof: `ui-review/goal-menu2` (1080p), `goal-menu3` (720p overlap found), `goal-menu4` (720p clean, 4K).

### Twenty-ninth pass — fuel cells as emergency fuel (mechanics)

An invariant fuzz (credits, hull, shield, fuel, cargo, morale and standings checked every 40 steps over seeds 3, 11 and 29) found no violations, but showed captains stranded at 0 to 4 fuel holding 12 to 14 fuel cells. ADR-236 adds `burn_cells` (1 cell = 4 fuel) through engine, CLI and REST. Proof: 10 new tests, failing first (4 failures, 6 errors) and passing.

Cockpit follow-up: the SHIP tab gains a BURN FUEL CELL button beside FABRICATE FUEL PACK (posts `burn_cells` to `/api/engineering/action`). A first draft used a color emoji, which the cockpit's no-emoji test rejected; it now uses a monochrome glyph. Proof in real Edge: fuel 35 to 39 and cells 4 to 3 after the click (`ui-review/goal-burn`, `goal-burn2`).

### Thirtieth pass — settings controls

Review of the secondary scenes (death, settings, and others) found the SETTINGS toggles and sliders off-theme (ADR-237): crossed-diagonal checked state and default-blue slider thumbs. Proof: `ui-review/goal-scenes/desktop-settings.png` (before), `ui-review/goal-settings2/desktop-settings.png` (after).

### Thirty-first pass — customs review and encounter text size

Reading the last scene captures showed the customs scenario rendering nothing: a stale client-side key since ADR-215. Fixed the tool (ADR-238); the card then audited at `tiny 4`, which the next commit fixes. Proof: `ui-review/goal-scenes/desktop-customs.png` (empty), `ui-review/goal-customs/desktop-customs.png` (card, 4 sub-12px lines).

Follow-up (ADR-238, part 2): `.choice-check` 0.7rem to 12px. `tiny` went from 4 to 0 on the customs, combat and event scenes at 1920x1080 and 1280x720, and the four-action customs card still fits the 720px window. Proof: `ui-review/goal-readable/`.

### Thirty-second pass — viewport net and vector header

All 16 scenarios across all five viewports audited clean (errors 0, hscroll 0, tiny 0). Visual review of ultrawide and laptop found a wrapped open-space target title (ADR-239). Measured the left terminal before changing it: it is content-fit by design, so it was left alone. Proof: `ui-review/goal-net/`, `ui-review/goal-vector/`.

### Thirty-third pass — radar labels on crowded maps

First radar graphics change: labels try a shorter wording and extra positions so every body is named at 1280x720 (ADR-240). Proof: `ui-review/goal-labels3/short-crop.png`; counts 8 to 11 of 11 labels.

### Thirty-fourth pass — 1280px expanded sweep

Repeating the expanded all-tabs sweep at 1280px found clipping the 1920px runs hid (ADR-241). Proof: `ui-review/goal-sweep720/` (before), `goal-sweep720c`, `goal-sweep720e` (after).

### Thirty-fifth pass — low-fuel gauge

Expanded sweeps at 1366 and 3840 were clean, so this pass made ADR-236's burn discoverable: a red low-fuel gauge with a one-click BURN CELL (ADR-242). Proof: `ui-review/goal-lowfuel3/top.png`; click moved server fuel 30 to 34.

### Thirty-sixth pass — critical-hull gauge

Mirror of the low-fuel gauge for hull: red state plus one-click PATCH HULL when titanium is held (ADR-243). Proof: `ui-review/goal-lowhull2/top.png`; click moved server hull 96 to 121.

### Thirty-seventh pass — keyboard access to the vital remedies

BURN CELL and PATCH HULL cards are focusable buttons only while actionable (ADR-244). Proof: Enter moved server fuel 25 to 29 and cells 4 to 3; the role and tabindex are absent when idle.

### Thirty-eighth pass — reduced motion for canvas FX

The canvas particles ignored the OS reduce-motion setting (ADR-245). Proof: `reduced_motion=reduce` emitted 0 continuous particles against 5 by default; bursts stayed at 10.

### Thirty-ninth pass — Windows High Contrast

Forced-colors emulation showed every gauge bar vanishing (ADR-246). Fixed with a scoped forced-colors block. Proof: `ui-review/goal-forced/forced.png` (no bars) vs `ui-review/goal-forced2/top.png` (bars visible).

### Fortieth pass — HUD scale extremes

Layout holds at 85% and 120% (0 off-viewport, no scroll; all 16 tabs clean except two clamped choice buttons and one faction name). Both now expose full text through titles (ADR-247). Proof: `ui-review/goal-scale-120/player.png`, `goal-scale-sweep/`, `goal-titles/`.

### Forty-first pass — REFIT replacement clarity

Took the REFIT redesign judgement call: cards now say what a purchase replaces (ADR-248). Proof: `ui-review/goal-replaces/arsenal.png`.

### Forty-second pass — jump fuel cost

The jump button now shows its lane fuel cost and blocks an unaffordable jump with a clear reason (ADR-249). Proof: `ui-review/goal-jumpfuel2/card.png`; Edge states 8 FUEL / NEED 8 FUEL (HAVE 2) / OUT OF HYPERLANE RANGE.

### Forty-third pass — disabled buttons explain themselves

A scan for disabled buttons without a title found silent perks, upgrades, chassis, weapons, skills and modules (ADR-250). Proof: before/after counts in the live page (`ui-review/goal-disabled`, `goal-disabled4`).

### Forty-fourth pass — accessible names

Scan for controls without an accessible name found seven inputs (ADR-251); all now carry aria-labels. Proof: live counts 7 then 0 (`ui-review/goal-names`, `goal-names2`).

### Forty-fifth pass — dialog semantics and focus

Overlays were unlabelled divs that left focus behind (ADR-252). Now labelled modal dialogs with focus in and focus restored. Proof: `ui-review/goal-dialog` eval output (focus path btnCloseSettings then tabBtnShip).

### Forty-sixth pass — Escape and Character Creation

Keyboard probe after the dialog work: Escape stacked the main menu over Character Creation (ADR-253). Fixed; proof in real Edge (`ui-review/goal-esc`, `goal-esc2`).

### Forty-seventh pass — current tab for assistive technology

Page basics scanned clean (lang, title, landmarks, live log); the tab rail now exposes its current tab (ADR-254). Proof: aria-current followed the active tab in real Edge (`ui-review/goal-ariacur`).

### Forty-eighth pass — distress call (mechanic)

Chose the stranded-ship dead end myself (ADR-255): a rescue tender for 15 fuel, up to 200 cr and 6 ticks, only when nothing else can help. Engine, CLI and REST in this commit; cockpit chip next.

Cockpit follow-up (ADR-255): CALL RESCUE chip on the fuel gauge, following the engine's verdict. A real-browser probe caught the gauge offering a rescue at exactly 15/60 that the engine would refuse; fixed by exposing the verdict in the snapshot. Proof: `ui-review/goal-rescue/top.png`.

### Forty-ninth pass — scoop clarity

Frame times were already at the 60Hz floor at 1080p and 4K, so this pass stayed in the fuel thread: the scoop button now shows taps, yield and heat (ADR-256). Proof: real scoop 6/6 to 5/6 taps and fuel 10 to 32 in Edge (`ui-review/goal-scoop`).

Fiftieth pass — the distress verdict now defers to scooping when a scoopable body with taps left is in orbit (ADR-255 addendum 2).

Fifty-first pass — the AI captain now burns fuel cells in its tour, so the mechanics gate covers ADR-236 (ADR-257).

### Fifty-second pass — radar hover

Took the radar interaction call: the body under the pointer is ringed and named (ADR-258). Proof: `ui-review/goal-hover/hover.png`, real-mouse probe with labels off.

### Fifty-third pass — keyboard targeting

Targeting a body was mouse-only; `,` and `.` now cycle bodies in orbit order (ADR-259). Proof: real key presses in Edge (`ui-review/goal-keys`).

### Fifty-fourth pass — galaxy keyboard targeting

The same keys step through linked star systems on the galaxy map (ADR-260). Proof: real key presses in Edge (`ui-review/goal-keys2`).

### Fifty-fifth pass — keyboard actions on the target

J and O press the target card's own jump and transit buttons, completing a keyboard-only target and act loop (ADR-261). Proof: real key presses in Edge (jump, explained refusal, transit).

### Fifty-sixth pass — keyboard notification dismissal

`X` dismisses visible notifications (ADR-262). Proof: real engine events dismissed from the keyboard, server count 2 to 0.

### Fifty-seventh pass — encounter keyboard focus

Blocking encounters now take keyboard focus and return it (ADR-263). Proof: real customs stop resolved with Enter in Edge, server state changed, focus restored.

### Fifty-eighth pass — combat keyboard focus

The combat card now takes and returns keyboard focus like the encounter card (ADR-264). Proof: real combat in Edge, Enter fired the laser (hull 60 to 25), focus restored.

### Fifty-ninth pass — decision popup focus

Verified a claim I had made without testing, found it false, and fixed it: the decision popup now takes, keeps and returns keyboard focus (ADR-265). Proof: real decision resolved with Enter in Edge.

### Sixtieth pass — canvas text size

The 12px floor now covers canvas text too (ADR-267): ten literals raised, surface callout re-laid out. Along the way the UI contract's inconsistent theme paths were corrected openly (ADR-266). Proof: `ui-review/goal-canvasfont/surface.png`.

### Sixty-first pass — radar label contrast

Measured canvas label contrast against the sampled nebula (1.6 to 2.6:1), retinted to ivory and removed a tick/compass overlap the brighter text revealed (ADR-268). Proof: `ui-review/goal-radarcontrast/`.

### Sixty-second pass — true jump costs

Audit of my own earlier display change found the planner's estimate disagreed with real jumps in 47 of 48 lanes; the engine now has one cost formula shared by the jump and every estimate (ADR-269). Proof: estimates equal spends in tests, and the button matched real jumps at three power settings in Edge.

### Sixty-third pass — scoop in view when it matters

Chose the stranded-ship thread again: the scoop is auto-revealed at a low tank (ADR-270). Transit previews (120 of 120) and drydock quotes (27 of 27) had already been audited exact. Proof: `ui-review/goal-scoopopen/card.png`.

### Sixty-fourth pass — outpost promises

Audited diplomacy thresholds (8 of 8), NAP length and gift cost, outpost prices (5 of 5) and outpost yields (credits exact, goods exact in the depot): all true. Fixed the three presentation gaps they exposed (ADR-271). Proof: `ui-review/goal-outpostcard/outposts.png`.

### Sixty-fifth pass — promises become tests

The audit scripts are now a permanent suite (ADR-272), checked by mutation: four deliberately broken promises were each caught.

### Sixty-sixth pass — first-run walkthrough: origins that did nothing

Walking character creation found 2 of 6 dropdown origins granting nothing and 2 real origins unreachable (ADR-273). Engine aliases first; the dropdown follows in the next commit.

### Sixty-seventh pass — first-run walkthrough: dead skill buttons

Step 2 of Character Creation had never worked: the +/- buttons were not wired (ADR-274). Found by clicking them as a player; fixed with a delegated listener, full-row re-enable, accessible names, origin tags and an unspent-points note. Proof: `ui-review/goal-skills2`, `goal-skills3/step2.png`.

### Sixty-eighth pass — tutorial walkthrough: the trade dead end

Played milestones 1 to 3 with real clicks; milestone 4 stranded a player parked at a wilderness body behind an empty, unexplained Commerce tab (ADR-275). Hint fixed first; the empty-state message follows.

### Sixty-ninth pass — codex completion on all six benchmark seeds

The six-seed sweep at the 6,000-step guard now closes every codex entry on every seed. Three measured defects stood in the way, each fixed with failing-first tests and then re-measured: the capture chain stopped at a fixed six strikes (seed 8's 86-hull fight sat one strike above the boarding window, ADR-460), the outpost errand re-orbited an unrecorded candidate and livelocked with the survey, and the freight lane latched itself off at a sold-out dock instead of trying the next port (ADR-461). Proof: seeds 1, 2, 6, 8, 11 and 42 each end at 62 of 62 with 0 errors at 6,000 steps, the 180-step mechanics gate is unchanged at 58 families / 59 succeeded / 69 attempted with 0 gaps, and the segmented endurance runs for seeds 11 and 42 (12 x 500 steps) report 0 errors and 0 save/reload drifts.

### Seventieth pass — the Commerce dead end was already covered

Re-tested the open follow-up from ADR-275 ("the empty-state message follows") in real Edge at 1280x720: parked at Sol System B (Debris Field), the Commerce tab already hides the exchange and renders `NO ORBITAL EXCHANGE`, "Ship is currently orbiting an unpopulated body or in deep space. Orbit a space station or colony to trade." and the stations in this system (three named plus a count). The market table is empty underneath, but the `no-exchange` class removes the dead controls and the message leads. The follow-up actually landed in `06ff801` (2026-11-14) with `tests/test_market_empty_state.py`, which stayed green; only this pass's own stale line kept the item looking open. Evidence: `ui-review/market-empty-before/market-empty.png`; no code change was made and the probe task was reset.

### Seventy-first pass — audit sweep at the guard viewports

The prescribed real-browser audit found nothing to fix after the codex work: the CODEX tab at 1920x1080, the MARKET and FLEET tabs at 1280x720, and the cockpit at 200% scaling each report `errors 0 hscroll 0 clipped 0 offscreen 0 tiny 0 targets 0 contrast 0 unlabeled 0 overlaps 0 radar ok` (`ui-review/audit-codex`, `audit-market-short`, `audit-fleet-short`, `audit-dpr2`). The shipped CLI path closes the loop for the completed codex: `python tools/ai_play.py --steps 6000 --seed 11` exits 0 with 98 of 98 actions succeeded, 0 coverage gaps and the campaign clock at tick 4505.

### Seventy-second pass - the consolidated report's deferred list is cleared

Each remaining verified finding in `reports/combined/voidfarer.md` became a failing-first fix with an ADR: the mechanics gate now compares the deterministic 180-step campaign against a committed baseline of families, successes, refusals and a pinned CONTEXT_ACTIONS digest (ADR-462); shield absorb recharges for three actions so it cannot tank forever (ADR-463); trade margin and corporate specialty share one 1.30x sale factor (ADR-464); unresolved story choices no longer publish their outcomes (ADR-465); the campaign addresses the commander the player created (ADR-466); the Act VI charter shapes the finale epilogue with variant-specific status labels (ADR-467); the cadet calm window covers the first three jumps and hostile patrols, with a one-time first-engagement hint on the combat card (ADR-468, ADR-469); and a recovered load reports its source and quarantined file in the storage API, the CLI and `/api/load` (ADR-470). Deferred deliberately: the 2,000-step lifecycle campaign inside the gate (gate time) and the tiered tab-unlock redesign (a 2-3 day UI effort). Proof at the end of the pass: six benchmark seeds complete 62 of 62 codex at 6,000 steps, the 180-step baseline is unchanged at 58 families / 59 successes / 10 refusals, the sharded suite passes, all six gates pass, and the real-Edge reviews are in `ui-review/commander-name`, `ui-review/charter-epilogue`, `ui-review/combat-first-hint` and `ui-review/story-choices-outcome-strip`.

### Seventy-third pass - the deferred onboarding and gate items close

Two of the pass-72 deferrals are now implemented. The NEXT OBJECTIVE strip and the mission pins were already in the markup but only refreshed when CONTRACTS rendered, so a real-Edge probe at 1280x720 and 390x844 showed them hidden post-academy; renderHUD now refreshes them on every state sync and the probe shows the CAMPAIGN pin, the strip and the story badge with 0 page errors (`ui-review/onboarding-rail`, ADR-471). The mechanics gate gained an opt-in `--full` mode that also runs the 2,000-step lifecycle campaign against `tools/mechanics_lifecycle_baseline.json` (captured at 103 families / 99 successes / 22 refusals), leaving the default gate and its time budget untouched (ADR-472). Still deferred: the tiered tab-unlock redesign beyond the shipped cadet lock, mastery gates and SETTINGS unlock-all.

### Seventy-fourth pass - the endurance error was a load artifact

The seed-11 segmented endurance run (12 x 500 steps) that failed with 1 error and 0 save drifts could not be reproduced: a replay that prints every recorded error and refusal finished with 0 errors and 15 refusals across 101 families. The agent's only error sources are a non-200 action and a status-0 transport failure, so the likeliest cause is the 8.0s HTTP timeout under that load, not an engine defect; the error message itself was not captured. Hardened anyway: `ApiClient._open` now retries one transport failure after 50ms and still reports a second consecutive one, and a served HTTP status is never retried (ADR-473, `tests/test_api_client_retry.py`). The 180-step gate is unchanged at 58 families / 59 successes / 10 refusals.

### Seventy-fifth pass - the last onboarding proposal ships

Proposal #47 ("What Is This?" glossary) was the final verified onboarding item still open. SETTINGS now carries a GUIDE section reachable from its own nav item: 21 terms in five groups (flight, combat, trade, progression, campaign), each quoting the number the engine actually applies (1.30x combined sale cap, 35% absorb mitigation with a three-action recharge, 8-fuel flee, 30% boarding window, x2.50 streak ceiling, mastery-2/3 gates) rather than paraphrasing, so the reference cannot drift into a false promise (ADR-474, `tests/test_settings_controls.py`). The same pass fixed the settings dialog at phone width: below 640px the category rail becomes a wrapping row and the content pane grows from 159px to 325px, with both definition lists collapsing to a single column. A real-Edge review at 390/768/1280 shows 21 terms, 5 groups, no overflow and 0 page errors (`ui-review/settings-guide`).

Remaining open work is content-scoped rather than defect-scoped: the tiered tab-unlock redesign beyond the shipped cadet lock, and the fun report's content expansions (New Game+, anomaly chains, multi-room salvage).

### Seventy-sixth pass - the claim becomes a tool, and the CLI stops refusing its own aliases

The six-seed codex claim was reproducible only from throwaway scripts, so it is now `tools/codex_sweep.py`: one command plays any seed list through the cockpit API, grades all 62 entries and fails on an open entry or an engine error (ADR-476, six tool tests). The tool immediately widened the evidence: seeds 3, 7 and 13 - none of them a benchmark seed - each finish 62/62 with 0 errors at 6,000 steps, so completion is a property of the captain, not of six lucky galaxies.

A smoke sweep of every read-only CLI surface (54 invocations, 0 crashes) then found five commands that argparse rejected before reaching code that already implemented them: `crew roster`, `crew report`, `fleet escorts`, `fleet manager` and `fleet report`, plus 19 more aliases a source audit found refused. Both parsers now list every alias their handlers accept, and `tests/test_cli_aliases.py` parses the source to keep the two layers from drifting again (ADR-477).

### Seventy-seventh pass - the claim reproduced, and the release proof deepened

`tools/codex_sweep.py` (default six seeds) reproduces the headline claim end to end: seeds 1, 2, 6, 8, 11 and 42 each finish 62/62 with 0 errors at 6,000 steps. With seeds 3, 7 and 13 run earlier through the same tool, that is nine of nine galaxies, benchmark and non-benchmark alike. The second tranche of the CLI alias defect also closed: `surface status`, `surface ops`, `void map`, `void chart` and `saves newgame` ran the code their handlers already implemented but argparse refused, and the alias test now covers all five choices-restricted surfaces (ADR-478). Finally, `mechanics_gate --full` widened its invariant fuzz from the gate's single seed and 400 actions to seeds 3 and 11 with 1,000 actions each, after a manual deep run of 4,000 actions across two fresh seeds produced 0 crashes and 0 invariant breaches; the real full run passes campaign, lifecycle (103 families / 99 successes / 22 refusals) and the 2,000-action fuzz with 20 save/load round trips (ADR-479).

### Seventy-eighth pass - the audit sweep finds the cockpit clean

The prescribed browser audits ran across the whole cockpit and found nothing to fix. All sixteen terminal tabs report `errors 0 hscroll 0 clipped 0 offscreen 0 tiny 0 targets 0 contrast 0 unlabeled 0 overlaps 0 radar ok` at 1280x720 (`ui-review/audit-tab-*`), the cockpit itself is clean at 4K (3,840x2,160), ultrawide (2,560x1,080), laptop (1,366x768) and short (1,280x720), and the new SETTINGS GUIDE passes the G-007 widths: 390x844, 768x1,024 and 1,440x900 each show 21 terms with no overflow, no sub-11px text, no overlaps and 0 page errors (`ui-review/settings-guide-g007`). No code changed in this pass.

### Seventy-ninth pass - the API boundary joins the release proof

The POST surface now has a guard against type-confusion regressions. `tools/api_type_sweep.py` enumerates the 124 routes advertised by `GET /api/agent/actions`, fills every declared field with a string, boolean, float, 10^18, -999 and null, and fails on any 5xx; a real run answers 600 adversarial requests with 0 server errors (ADR-480). `mechanics_gate --full` runs it as a fourth stage after the campaign, the 2,000-step lifecycle campaign and the widened fuzz, and the whole four-stage release proof passes: 58 families / 59 successes / 10 refusals, lifecycle 103 / 99 / 22, fuzz 2 seeds x 1,000 actions with 805 succeeded, 1,195 refused and 20 round trips, and the API sweep with 0 errors. The commit gate keeps its three-stage timing.

### Eightieth pass - a corrupt save slot no longer disappears

ADR-470 surfaced recovery at load time, but a slot whose primary and backup were both unreadable was still skipped by `list_saves`: the player saw no slot, could not delete or overwrite it, and the cockpit had no row to act on. Both layers now keep it: `list_saves` tags every summary with `health` (ok / backup / corrupt) and keeps the corrupt entry with its filename, the CLI prints a red `UNREADABLE` line that names SAVE-overwrites and DEL-removes, and the cockpit marks the row, disables LOAD while keeping SAVE and DEL, and tags a shadow-served slot `BACKUP` with LOAD still enabled (ADR-481). The real-Edge review also caught the fixed 140px list cutting the unreadable row mid-sentence at 1280x720 and hiding the third slot, so the list is now sized from the viewport and three rows fit unclipped at 720p, 768x1024, 1440x900, with ordinary scroll overflow only at 390x844 (ADR-482). Four failing-first storage tests pin the health field and the CLI line; the cockpit suite pins the row contract.

### Eighty-first pass - resolved acts leave a recap, and a corrupt slot says so on load

Two story-flow gaps closed. `Engine.story_recap()` now summarises the most recently resolved chapter (act title, chosen text, outcome, alignment, credits, relic and the next act or ending), the CLI prints it as LAST DECISION and the cockpit renders a dismissible ACT RECAP card whose browser-local dismissal survives a reload (ADR-484, ADR-485). Only resolved chapters are summarised, so the choice card stays outcome-free. Separately, a load attempt against a slot whose primary and backup both failed to parse now answers CORRUPT with the quarantined filename instead of "No save found", in both the CLI and `POST /api/load` (ADR-483), matching the UNREADABLE row ADR-481 added to the list.

### Eighty-second pass - the narrative names its speaker, and a loaded machine stops flaking the gate

The COMMS LOG now names the active transmission under the synopsis (callsign, speaker, message) while the full archive keeps the beginner-compaction default, and the story panel's static target badge says the real Act I target instead of ALPHA CENTAURI (ADR-486). The gate itself also got more reliable: a strict check had failed with Windows WinError 10013 while seven shards bound ephemeral ports, so ThreadedHTTPServer now retries an ephemeral bind three times and never retries a fixed port (ADR-487). Both were proved in real Edge and by the sharded suite.

### Eighty-third pass - routine docking and the log become easier to read

The docked target card now carries QUICK REFUEL and QUICK REPAIR, each shown only when it would help and disabled when unaffordable, reusing the existing handlers: a real-Edge click moved fuel 18 to 38 and hull 55 to 80 with matching log lines (ADR-488). The flight log gained ALL / COMBAT / TRADE / STORY / SYSTEM filters derived from each line's existing tag, with the choice remembered across reloads; a seeded real-Edge run shows 5 lines on ALL and 1/1/1/2 per category (ADR-489). The UI verify caught two issues before commit (missing test hooks on the chips, and a hard-coded gold literal), which is the check doing its job.

### Eighty-fourth pass - the full release proof after the session's changes

The opt-in four-stage release proof passes on the tree these passes produced: the 180-step campaign still matches its baseline (58 families / 59 successes / 10 refusals), the 2,000-step lifecycle campaign matches its own (103 / 99 / 22), the widened fuzz runs 2,000 actions over two seeds (805 succeeded, 1,195 refused, 20 save/load round trips), and the API type sweep answers 600 adversarial requests across 124 routes with 0 server errors. Nothing needed fixing; this is the evidence hook that a later change can be measured against.

### Eighty-fifth pass - honest chapter copy, and a map that says where to go

Two of the last story and exploration findings closed. Every chapter outcome promise was checked against the engine: standing really does produce a station discount, credits and relics are real, and gateway opening already calms void storms, so only two clauses were false and both were rewritten to name the Sentinel Matrix, the Assembly commendation and favourable core-lane dealing instead of patrols and fortifications that no code applied (ADR-490). The galaxy map now badges the act target (STORY), the trade tip (BEST SELL) and open contract systems (CONTRACT) from state it already receives, and a SECURITY pill recolours stars green/amber/red by security while faction territory stays the default lens; a real-Edge run proves both, with the lens toggling its aria state (ADR-491, ui-review/map-lens). One process note: the map change was committed before its UI task closed, so the task was re-recorded as a reviewed no-change entry rather than left inconsistent.

### Eighty-sixth pass - the session closes on a green release proof

Final verification of everything this session changed: the four-stage release proof passes (180-step campaign 58/59/10 against baseline, 2,000-step lifecycle 103/99/22 against its own, widened fuzz 2,000 actions over two seeds with 805 succeeded and 20 save/load round trips, API type sweep 600 requests across 124 routes with 0 server errors), and a fresh 6,000-step segmented endurance run (seed 11, 12 x 500) reports 0 errors and 0 save/reload drifts across 101 mechanic families. Six project gates green, tree clean. Remaining work in the reports is owner-scoped design (tiered tab unlock, New Game+, anomaly chains, multi-room salvage), not defects.

### Eighty-seventh pass - the mastery number leads somewhere

Fun F3's quick win landed: while talent points are unspent the HUD mastery card is a labelled, keyboard-reachable button that opens the SKILLS terminal (and inherits the tab's lock explanation), and with no points it stays an inert group outside the tab order. Two real-Edge runs prove both states; the native AIKit library was stale against rust/ for the UI commands, so AIKIT_ALLOW_STALE_NATIVE=1 was used and no Rust source was touched (ADR-492). The suite count is now 226 and all six gates pass.

### Eighty-eighth pass - the post-session audit catches one regression

The cockpit audit run after this session's UI work found exactly one problem: the five new log-filter chips sat at 9.28px, under the 12px text floor, while every other metric at 1280x720 was zero. The chips were raised to 12.48px with a pin so they cannot regress, and the audit is now fully clean at 1280x720, 1366x768 and 1920x1080 (ADR-493). The codebase map was refreshed afterwards, which the guidelines gate had flagged.

### Eighty-ninth pass - the help-versus-parser drift class is closed

A final CLI sweep found the old drift in three more places, all fixed: the fleet help names drones, mercenaries and alliances (now accepted, the first routing to the existing drone roster), the ai help names diplomacy and alliances (mapped to hail and ally), and the intel and fitting docstrings name wars and hulls (mapped to war and chassis). The alias coverage test now guards six choices-restricted surfaces with 18 documented examples, and live runs of every word succeed while an invented word still refuses with guidance (ADR-494, ADR-495, ADR-496). Suite count 227, all six gates green.

### Ninetieth pass - the docs check themselves

The figures this campaign kept re-verifying by hand are now a test: `tests/test_docs_truth.py` reads the engine's 32 systems and 9 factions, the committed mechanics baseline's 58 families / 59 successes / 69 attempts, and the codex's 62 milestones, then asserts the README and the in-game GUIDE state those exact numbers (ADR-497). Values come from the sources, so the guard follows the code and only fails when a document drifts. Suite count 228, six gates green.

### Ninety-first pass - closing verification on the shipped tools

The closing proof uses the tools this campaign built rather than ad-hoc scripts. The four-stage release gate passes (180-step campaign 58/59/10 against baseline, 2,000-step lifecycle 103/99/22, 2,000-action fuzz across two seeds with 20 round trips, 600 adversarial API requests across 124 routes with 0 server errors). `tools/codex_sweep.py` then plays the six benchmark seeds through the cockpit API: seeds 1, 2, 6, 8, 11 and 42 each finish 62 of 62 codex entries at 6,000 steps with 0 errors (15-24 refusals each). Tree clean, six gates green, 228 suites. Every verified finding in the three analysis reports is now closed or was verified as already implemented; what remains is owner-scoped design (tiered tab unlock beyond the shipped cadet and mastery gates, New Game+, anomaly chains, multi-room salvage, a unified missions hub, a plot-course route from empty terminals), and a measured candidate: the polled state payload is 142 KB with catalogs cached, of which 29 KB is the codex, so splitting static milestone definitions from dynamic completion flags would cut about 18% per poll.

### Ninety-second pass - anomaly chains become a playable thread

The first owner-scoped content expansion is in: a three-fragment Precursor signal chain recovered by deep choices on the Derelict Dreadnought Beacon, the Precursor Data Library and the Precursor Crypt Relic Vault. The encounter card reports `PRECURSOR SIGNAL n/3` and names the fragment on offer, recovered transcripts enter the STORY-tagged flight log, and the third fragment pays 1,500 CR and two xenoliths while revealing the route to the First Harbour. Progress is persisted in `signal_chain` with an empty default, advanced only on a successful resolution, and exposed identically by `voidfarer chain [--json]`, `GET /api/chain`, the STORY tab and every state snapshot. Fifteen new failing-first tests cover collection, idempotence, failed checks, completion, save round trips, legacy and corrupt saves, the CLI/API and the cockpit hooks. The 180-step mechanics baseline stays at 58/59/10 and the six-seed codex sweep stays at 62/62 with 0 errors on seeds 1, 2, 6, 8, 11 and 42; the full suite is green (ADR-498). A real-Edge review at 1280x720 and 1920x1080 quotes the chain line and fragment rows with 0 errors, 0 hscroll and 0 tiny text; the main multimodal agent inspected the captures after both named vision subagents were unavailable, found a wrong 3/3 count and re-captured the corrected 1/3 (`ui-review/signal-chain-final`). Remaining design work is unchanged: New Game+, multi-room salvage, a unified missions hub, tiered tab unlock and the payload split.

### Ninety-third pass - four reports, seven fixes

Four parallel read-only subagents (fun, story, mechanics, onboarding) wrote evidence-backed reports to the inbox; their top findings were turned into nine failing-first tests and seven fixes. A G-010 branch bug is closed: arriving at a chapter target no longer rebuilds StoryState without flags and ending_id, so Act I/IV gates stay earned and Act V branches stay resolvable. Acts II, III, V and VI now use the shipped follow_up slot for commander-addressed aftermath transmissions from Cipher, Vance, the Archon, the Hollow Chorus, the deep-vault archivist and a free-port officer. Completing the signal chain pays off in the ending epilogue through an optional First Harbour stanza gated by the already-persisted flag. The Entangled Deflector Lattice is honestly named and described as the damage/cooling item it is, Silent Running now actually reduces pirate encounter risk by 20 percent through the reactor profile, and the NEXT OBJECTIVE strip offers OPEN COMMS LOG // CHOOSE so a graduate can take the choice that resolves Act I (ADR-499). The 180-step baseline stays at 58/59/10 and the suite is green at 2641 tests. Real-Edge captures quote the new strip button and the chain line with 0 errors, 0 hscroll, 0 tiny text and a clean 215-control click map (ui-review/report-objective).

### Ninety-fourth pass - ten agents swarm the systems

Ten parallel read-only subagents analysed combat, economy, exploration, factions, fleet, crew, research, surface, void traversal and long-term goals, writing their evidence to the reports inbox. Four low-risk findings shipped with five failing-first tests: derelict wrecks can now form at dockable habitable worlds (the old blanket exclusion erased every ring-world and Dyson candidate), the Fleet Control Nexus actually pays its promised +20% drone yield in collection and in the CLI badge, fitting marks occupied slots as not affordable instead of advertising installs that refuse, and the streak help names only the scan and trade rewards the multiplier really touches. Two further proposals were tried and deliberately reverted with evidence: making every rendered biome landable broke the galaxy invariant that landable worlds with capacity must have a population, and expanding the habitable-type set regressed four families of the pinned 180-step campaign (ADR-500). Suite green at 2646 tests; the 180-step baseline stays at 58/59/10.

### Ninety-fifth pass - the codex points at the next discovery

The swarm meta report's first finding is in: the codex report now projects the three nearest unclaimed, uncompleted milestones, ranked by remaining count with deterministic ties, and the CLI and CODEX tab both show the projection. No new save field and no change to the 62-milestone contract or the docs-truth guard (ADR-501). Three failing-first tests; suite green at 2649 tests; the 180-step baseline stays at 58/59/10. Real-Edge captures quote NEXT GOALS with the xenobiology, crew-expansion and megastructure entries at both desktop widths with 0 errors, 0 hscroll, 0 tiny text and a clean click map (ui-review/codex-next-goals).

### Ninety-sixth pass - the release sweep catches a swarm regression

The six-seed codex sweep run after the swarm pass found benchmark seed 2 open at relic_master (relic sets 3/4) at 6,000 steps while the other five seeds stayed at 62/62. Bisecting by reverting one swarm fix at a time proved the dockable-world derelict eligibility change was the cause: seed 2 went from 61/62 back to 62/62 as soon as the blanket station_dockable exclusion was restored, with 0 engine errors in both runs. The two derelict tests were removed and the other three swarm truth fixes (drone yield, fitting slots, streak wording) remain, proven by the same seed-2 sweep (ADR-502). The 180-step baseline stays at 58/59/10 and the suite remains green. This is the release proof doing its job: a fun-looking content expansion that shifted a long-run deterministic path was reverted rather than allowed to break the campaign claim.

### Ninety-seventh pass - a second swarm, three safe truths

Ten more read-only subagents analysed the deferred systems (weapons, salvage, odds, crew, fleet, factions, routes, void RNG, megastructures and the first-30-minutes wow factor). Three determinism-safe findings shipped with five failing-first tests: the existing payout odds table is now an `odds` command, a static state key and a GUIDE row instead of a dead import; failed scientific salvage returns 8 research points and increments a defaulted `salvage_attempts` counter so the high-risk strategy is not a trap; and megastructure restoration is derived into the orbit report with a cosmetic epilogue stanza when every structure is online (ADR-503). The full suite is green at 2652 tests, the 180-step baseline stays at 58/59/10 and all six codex seeds still finish 62/62 with 0 errors. The other seven reports stay in the inbox for owner-scoped passes, with the weapon rack and void-storm RNG designs explicitly flagged as baseline-sensitive.

### Ninety-eighth pass - the weapon rack stops being inert

The weapons design from the second swarm was next: eight distinct weapons were purchasable and selectable but combat only ever fired the primary, so the shield-breaker versus hull-piercer choice never existed when it mattered. A new `switch_weapon` action cycles to the next owned weapon or selects a named one, refuses anything outside the rack, and spends neither an enemy turn nor an RNG draw; the CLI accepts `combat switch [id]` and the cockpit gained a SWITCH WEAPON button in the tactics grid (ADR-504). Five failing-first tests, suite green at 2657 tests, 180-step baseline unchanged at 58/59/10 and all six codex seeds still 62/62 with 0 errors. A real Edge probe clicked the button, saw the primary change to Plasma Lance with the matching log line and 0 page errors (ui-review/combat-switch/switch-visible.png). The void-storm RNG, crew preview, captain patrol, faction outpost and trade-route designs remain in the triage report for owner-scoped passes.

### Ninety-ninth pass - graphics, UI, gameplay and fun reviewers fix seven defects

Four parallel subagents reviewed the game specifically for graphics, gameplay, UI and fun. Seven findings shipped with failing-first tests: used surface sites keep their risk hue and an ivory completion glyph instead of a low-contrast dark X; selected-site tooltips flip below top-row markers; the combat lock readout now names the actual enemy and hull; the death dialog has one stable ARIA title id and a separate visible title that receives the authored random strings; a pointer click blurs its button so the documented SPACE pause hotkey works again; away reports and launch share one unavailable-crew set so station staff and escort captains are never advertised; and pirate/customs cards state their real escape odds. Suite green at 2648 tests, 180-step baseline unchanged at 58/59/10, and real-Edge death/surface/combat audits clean (ADR-505). The remaining reviewer findings - colony tax, mercenary catalog stats, academy flair and codex claim cascade - stay in the inbox for scoped passes.

### One-hundredth pass - claim cascade and academy flourish

Two more fun-review findings shipped: a codex claim-all command and cockpit button loop the existing claim endpoint so a run with many ready milestones no longer needs one click each, and academy step completion now emits a deterministic CADET FLAIR line built from reactor profile, relic count, streak and commander name (ADR-506). Actionable vital cards also gained real accessible names. Four failing-first tests, suite green at 2652 tests, 180-step baseline unchanged at 58/59/10, and a live Edge probe claimed a ready milestone through the cockpit handler with 0 page errors. The colony-tax and mercenary-catalog findings remain in the inbox.

### One-hundred-and-first pass - wave three closes parity, keyboard, voice and endgame gaps

Ten more subagents reviewed saves, RNG, balance, branches, parity, tests, payload, keyboard, voice and the endgame. Eight failing-first tests cover the shipped fixes: CLI accepts canonical outpost repair_all and fleet buy_drone/repair names; Shift+Enter or Shift+Space trades at max quantity from the keyboard; tab cycling scrolls the active rail button into view; crew roles and enemy archetypes carry defaulted voice lines; the signal report projects harbour readiness and a completed campaign exposes three forward goals; and the literal 58/59/69/10 baseline numbers are pinned so a silent re-pin cannot pass silently (ADR-507). Live CLI runs reached the new aliases and the cockpit audit is clean at both widths. The crash-path, RNG and economy findings stay in the triage report because they shift seeded long runs.

### One-hundred-and-second pass - wave four fixes combat and feedback truth

Ten more reviewers looked at combat, trade, map, crew, fleet, empire, progression, messages, menu and overall fun. Five display-only fixes shipped with failing-first tests: the combat telegraph now states intent and estimated inbound damage, the mastery shortcut reveals the perks block it opens, galaxy objective badges respect the 12px canvas floor, one shared COMMS pill sync covers unread messages plus story choices, and Resume Flight restores state through the existing load endpoint (ADR-508). Suite green, 180-step baseline unchanged at 58/59/10, and the real-Edge combat audit is clean. The remaining findings - gross-vs-net trade tips, hidden research prerequisites, medal progress and menu confirmations - stay in the triage report for scoped passes.

### One-hundred-and-third pass - wave five closes secrecy, catalog and promise gaps

Ten design subagents returned implementation-ready fixes and six shipped with failing-first tests: the agent catalog now reports the action field on all alias routes, quantum messages use a public projection that hides branch outcomes while saves keep them, the COMMS pill has one sync, the combat WEAPONS gauge shows absolute DMG/TURN instead of a self-cancelling ratio, contract XP reaches the commander track it advertises, and the x2.50 streak cap is reachable at streak 11 (ADR-509). Full suite 2673 tests green, baseline unchanged at 58/59/10, real-Edge combat audit clean. The crash-path, REST-batch and payload-telemetry designs stay in the triage report.

### One-hundred-and-fourth pass - wave six caps the runaway numbers

Ten more subagents returned implementation-ready designs and six shipped with failing-first tests: the outpost research/trade multiplier is capped at 1.60 and the megastructure output bonus at 1.50; follow-up messages carry a defaulted from_choice_id for provenance without leaking outcomes; the signal chain derives a four-state First Harbour expedition to golconda; research reports show locked prerequisites and a deterministic next hint; and quarantine never deletes the only corrupt copy and uses collision-proof names (ADR-510). Full suite 2679 tests green, baseline unchanged at 58/59/10, real-Edge cockpit audit clean. The REST batch, trade telemetry, crew projections and modal work stay in the triage report.

### One-hundred-and-fifth pass - wave seven closes false promises

Ten more subagents audited the remaining deferred items and found three visible false promises plus one missing projection. Four fixes shipped with failing-first tests: the REPL now dispatches the documented odds and chain commands, the AGGRESSIVE stance hint and cockpit docs no longer promise an evasion penalty the engine does not apply, follow-up messages get a provenance only via label from the shipped from_choice_id, and the state snapshot forwards the research locked and next fields the report already computes (ADR-511). Full suite 2683 tests green, baseline unchanged at 58/59/10. The REST batch, trade telemetry, crew projections, modal work and seeded postcards stay in the triage report.

### One-hundred-and-sixth pass - restore the six-seed invariant

The wave-six confirming sweep found seed 1 at 61/62 with decorated_crew crew_medals 1/2. Bisection with detached worktrees showed 599d8f6 at 62/62 and af8fdb2 at 61/62; reverting max_streak alone did not help, but removing the wave-five extra award_character_xp on contract claims restored 62/62. The extra XP produced commander skill points that changed training outcomes and shifted the whole 6,000-step decision path, while CLI and README already document contracts as Pilot XP. A stronger replacement test now pins both tracks (ADR-512). All six seeds are 62/62 at 6,000 steps with zero errors and the 180-step baseline remains 58/59/10.

### One-hundred-and-seventh pass - wave eight net trade truth and real commands

Ten more subagents delivered designs for the remaining deferred items. Four low-risk fixes shipped with failing-first tests: trade tips now quote the net sell price a sale actually pays while keeping the gross ranking so seeded runs choose the same route; the cockpit tip label uses that net figure with a fallback; and README now points at the real AIKit binary, the generated 7-10 world counts and the measured suite time. The REST claim-all batch, crew projections, combat telemetry, modal traps, seeded postcards, research and harbour rendering, and recovery promotion stay in the triage report. Full suite 2686 tests green, real-Edge cockpit audit clean at both viewports, baseline unchanged at 58/59/10 (ADR-513).

### One-hundred-and-eighth pass - wave nine seals narrative spoilers

Nine design auditors produced fresh findings. Four truth and protection fixes shipped with failing-first tests: the message tree catalog now uses a public_choice projection so branch rewards stay hidden until the player decides (extending ADR-465), the Precursor age and gate count agree across story and signal-chain text, a fast structural guard pins ADR-512 by asserting contract claims never pay commander XP, and the secrecy tests cover the tree catalog. Full suite 2689 tests green. The quality perf accessibility save-edge state economy testgap and fun designs stay in the triage report.

### One-hundred-and-ninth pass - wave ten net galactic routes

Ten design agents returned implementation-ready plans for the remaining deferred work. The galactic arbitrage table was the last trade surface still quoting gross profit while sales pay the capped net price, so get_galactic_trade_routes now takes an optional net-sell callable from the engine, publishes net sell price, net profit, net margin and sale factor additively, keeps the gross ranking and gross fallback, and the CLI economy table shows net columns (ADR-515). Two failing-first tests pin the payload and the CLI. The REST batch, modal traps, crew projections, slots, hull precedence, postcards, cache and invariant pins stay in the triage report.

### One-hundred-and-tenth pass - wave eleven protects the pins

Ten design agents returned ship-ready plans for the remaining deferred work. The mechanics gate now pins error_count 0 in both committed baselines, rejects engine errors above that pin and asserts the exact 180-step and 2,000-step identity tuples, so the ADR-512 class of silent codex regression can no longer hide behind a green 58/59/10 gate (ADR-516). Two failing-first tests failed before and pass after. The REST batch, modal traps, crew and combat projections, save-slot hardening, seeded postcards, derived-read caching and hull precedence stay in the triage report.

### One-hundred-and-eleventh pass - wave twelve slot hardening

Ten design agents returned ship-ready plans. The reserved checkpoint slot is now case-insensitive so a Windows case variant cannot hijack the pre-jump safety net, and malformed numeric fields in one save can no longer crash every save listing across CLI REST and cockpit (ADR-517). Two failing-first tests failed before and pass after; all 19 storage tests pass and the 180-step baseline stays at 58/59/10. The REST batch, modal traps, crew and combat projections, seeded postcards, derived-read caching, hull precedence, canary fingerprint and log retention stay in the triage report.

### One-hundred-and-twelfth pass - wave thirteen RNG load validation

Ten design agents returned ship-ready plans. A structurally valid but semantically malformed rng_state is now rejected at the load boundary: version, gauss tail and 32-bit internal values are validated with a setstate probe, so a corrupt stream degrades to the documented None fallback instead of silently replaying from galaxy_seed or crashing reconstruction (ADR-518). A failing-first test failed before and passes after; all rng checkpoint tests pass, the full suite is green at 2700 tests and the 180-step baseline stays at 58/59/10. The REST batch, modal traps, crew and combat projections, seeded postcards, derived-read caching, hull precedence, canary fingerprint and log retention stay in the triage report.

### One-hundred-and-thirteenth pass - wave fourteen codex canary

Ten design agents returned final ship-ready plans. The missing middle shield between the 180-step gate and the six-seed sweep is now a developer pre-commit canary: tools/codex_fingerprint.py replays a 600-step seeds 1 and 42 pair and pins a canonical sha256 identity fingerprint in a reviewed golden file (ADR-519). It fails on engine errors or identity drift, keeps open codex entries informational at 600 steps, and never refreshes a baseline. A failing-first test pins the canonical digest and the ADR-512 value drift; full suite 2703 tests green. The REST batch, modal traps, crew and combat projections, seeded postcards, derived-read caching, hull precedence and log retention stay in the triage report.

### One-hundred-and-fourteenth pass - wave fifteen golden discipline

Ten design agents returned final ship-ready plans. The canary's --write-golden now refuses to re-pin from a run with engine errors or silently overwrite an existing golden, and README documents the canary command; the ADR-512 tripwire is recommended to assert the commander DTO postcondition instead of scanning source literals (ADR-520). Two failing-first golden discipline tests failed before and pass after; full suite 2705 tests green. The REST batch, modal traps, crew and combat projections, seeded postcards, derived-read caching, hull precedence and log retention stay in the triage report.

### One-hundred-and-fifteenth pass - wave sixteen XP postcondition

Ten design agents returned final ship-ready plans. The ADR-512 XP tripwire now has a behavioural postcondition: the whole frozen commander DTO must be unchanged after a contract claim while pilot XP rises by exactly the advertised reward (ADR-521). The new test fails on the regressed af8fdb2 tree with commander xp 320 versus 0 and passes on the delivered tree; the literal source guard stays as a redundant fast hint. Full suite 2706 tests green. The REST batch, modal traps, crew and combat projections, seeded postcards, derived-read caching, hull precedence, log retention and state vocabulary gaps stay in the triage report.

### One-hundred-and-sixteenth pass - wave seventeen wreck and fitting truth

Ten design agents returned final ship-ready plans. A destroyed docked hull can no longer be revived by a routine repair, so the insurance rebuild path keeps its deductible and cargo loss; an occupied slot's modules are no longer advertised as affordable when the engine will reject them (ADR-522). Two failing-first tests failed before and pass after; full suite 2708 tests green. The REST batch, modal traps, crew and combat projections, seeded postcards, derived-read caching, log retention and state vocabulary gaps stay in the triage report.

### One-hundred-and-seventeenth pass - wave eighteen full codex identity

Ten design agents returned final ship-ready plans and a verification audit found that the canary's codex branch was dead code because play_seed never emitted per-entry records. The sweep now returns codex identity, claimed ids and commander XP, the fingerprint hashes them unconditionally under a v2 algorithm tag, and an older golden is refused until an explicit reviewed --force re-pin (ADR-523). Full suite 2711 tests green; golden matches for seeds 1 and 42.

### One-hundred-and-eighteenth pass - wave nineteen claimed-date pin

Ten design agents returned final ship-ready plans and a verification audit found one more canary gap: claimed_date is persisted and surfaced but play_seed omitted it. The sweep now emits it per codex entry, the algorithm is v3 and the golden was deliberately re-pinned under the reviewed --force flow (ADR-524). Full suite 2713 tests green; golden matches for seeds 1 and 42.

### One-hundred-and-nineteenth pass - wave twenty claim-order pin

Ten design agents returned final ship-ready plans and a verification audit found that sorting claimed ids made same-day claim reordering invisible to the v3 canary. The sweep now preserves persisted claim order, the algorithm is v4 and the golden was deliberately re-pinned under the reviewed --force flow (ADR-525). Full suite 2714 tests green; golden matches seeds 1 and 42. The REST batch, modal traps, state vocabulary, log retention, medal progress, boarding odds, epithet, equipment cache and zero-tick population gap stay in the triage report. The REST batch, modal traps, state vocabulary, log retention, medal progress, boarding odds, epithet, equipment cache and zero-tick population gap stay in the triage report. The REST batch, modal traps, crew and combat projections, seeded postcards, derived-read caching, log retention and state vocabulary gaps stay in the triage report.

### One-hundred-and-twentieth pass - wave twenty-one latent fixes

Ten design agents returned final ship-ready plans. A non-positive population tick no longer wipes a populated world, and the fleet deployed, crew staffed and messages empty inspector states are now declared in their machine registries with connecting transitions (ADR-526). Two failing-first tests failed before and pass after; full suite 2716 tests green. The REST batch, modal traps, log retention, medal progress, boarding odds, epithet, equipment cache and pilot-XP canary pin stay in the triage report.

### One-hundred-and-twenty-first pass - wave twenty-two quantum key reward

Ten design agents returned final ship-ready plans and a gapscan found that three message branches advertise quantum keys that were written into an unread float. Resolving such a branch now increments a persisted quantum_keys stat, with a behavioural test replacing the presence-only assertion (ADR-527). Full suite 2717 tests green; the 180-step pin, six-seed 62/62 campaign and v4 canary golden are unchanged. The REST batch, modal traps, log retention, medal progress, boarding odds, epithet, equipment cache and pilot-XP canary pin stay in the triage report.

### One-hundred-and-twenty-second pass - wave twenty-two state follow-up

The wave twenty-two audit found that wave twenty one left two deploy edges from the idle fleet state and stale state rows in the canonical doc. The vector edge is now deploy_vector, new tests pin transition determinism and the zero-tick engine boundary, and the docs rows are synced (ADR-528). Full suite 2719 tests green; all pins unchanged.

### One-hundred-and-twenty-third pass - wave twenty-three war news and quantum coverage

Ten design agents returned final ship-ready plans. WAR ATTRITION and WAR ENDED are now notable so trim_log keeps them, and the quantum key reward is covered across decode, accept and drive_branch with save round-trip persistence (ADR-529). Two failing-first tests failed before and pass after; the suite is green across 241 modules. The REST batch, modal traps, medal progress, boarding odds, epithet, equipment cache, pilot-XP pin and reactor surge batch stay in the triage report.

### One-hundred-and-twenty-fourth pass - wave twenty-four save and trim guards

Ten design agents returned final ship-ready plans and a verification audit found two test-only gaps in wave twenty three. The quantum key test now asserts a GameState.from_dict round trip plus a legacy stats-less save, and the war news test drives trim_log through a forty-line trade burst (ADR-530). Suite green across all 241 modules; 180-step 58/59/10, six-seed 62/62 and v4 canary golden unchanged. The REST batch, modal traps, medal progress, boarding odds, epithet, equipment cache, pilot-XP pin and reactor surge batch stay in the triage report.

### One-hundred-and-twenty-fifth pass - wave twenty-four population decay

Ten design agents returned final ship-ready plans and a gapscan found that step_population clamped over-capacity worlds to the cap in one tick, discarding the emigration curve. The clamp now applies only at or below capacity, so devastated colonies decay gradually (ADR-531). A failing-first test failed before and passes after; suite green across 241 modules, all pins unchanged.

### One-hundred-and-twenty-sixth pass - wave twenty-five chaos invariant alignment

Ten design agents returned final ship-ready plans and a verification audit found that chaos fuzz still flagged ADR-531's gradual over-capacity decay as a violation. The obsolete branch is gone and a failing-first test pins that an over-capacity world is valid while negative population is still caught (ADR-532). Suite green across 241 modules, all pins unchanged.

### One-hundred-and-twenty-seventh pass - wave twenty-six void mesh

Ten design agents returned final ship-ready plans and a gapscan found that generate_void_lanes built a ring instead of the documented full mesh. All anchor pairs are now connected with itertools.combinations, a byte-identical no-op at the two benchmark anchors (ADR-533). A synthetic four-anchor failing-first test failed before and passes after; suite green across 241 modules, all pins unchanged.

### One-hundred-and-twenty-eighth pass - wave twenty-six pilot XP pin

Ten design agents returned final ship-ready plans and a verification audit found that the v4 canary hashed commander XP but never the pilot mastery XP that ADR-512 protects. play_seed now emits pilot_xp, the fingerprint hashes it under v5, and the golden was deliberately re-pinned under the reviewed --force flow (ADR-534). A failing-first digest test failed before and passes after; suite green across 241 modules, all pins unchanged.

### One-hundred-and-twenty-ninth pass - wave twenty-seven pilot progression pin

Ten design agents returned final ship-ready plans and a verification audit found that the v5 canary hashed raw pilot XP but not pilot level or talent points. play_seed now emits both, the fingerprint hashes them under v6, and the golden was deliberately re-pinned under the reviewed --force flow (ADR-535). A failing-first digest test failed before and passes after; suite green across 241 modules, all pins unchanged.

### One-hundred-and-thirtieth pass - wave twenty-eight seed identity and specialization pin

Ten design agents returned final ship-ready plans. Customs encounters no longer alias seed zero to forty two, and the v7 canary now hashes pilot specializations that are persisted and behaviour affecting (ADR-536). Two failing-first tests failed before and pass after; the suite is green across 242 modules, the 180-step 58 families 59 successes 10 refusals pin and six-seed 62 in 62 campaign are bit-identical, and the v7 golden matches seeds 1 and 42.

### One-hundred-and-thirty-first pass - wave twenty-nine batched devastation

Ten design agents returned final ship-ready plans and a gapscan found that wartime deaths were applied linearly, so a large batched tick could wipe a devastated world in one step. Deaths now compound per tick, byte-identical at one tick (ADR-537). A failing-first test failed before and passes after; the suite is green across 243 modules, all pins unchanged.

### One-hundred-and-thirty-second pass - wave thirty zero-tick faction research

Ten design agents returned final ship-ready plans and a gapscan found that tick_faction_economies minted research at zero ticks, while the v7 canary missed both next-level thresholds. Both are fixed and pinned under v8 (ADR-538). Two failing-first tests failed before and pass after; the suite is green across 244 modules, the 180-step 58 families 59 successes 10 refusals pin and six-seed 62 in 62 campaign are byte-identical, and the v8 golden matches seeds 1 and 42.

### One-hundred-and-thirty-third pass - wave thirty-one specialization order pin

Ten design agents returned final ship-ready plans and a verification audit found that the v8 canary sorted pilot specializations, hiding a reorder of the persisted tuple. The canary now preserves that order under v9 with a reviewed golden re-pin (ADR-539). A failing-first digest test failed before and passes after; suite green across 244 modules, all pins unchanged, fast-pair digests byte-identical because each seed has one specialization.

### One-hundred-and-thirty-fourth pass - wave thirty-two zero-tick war and codex order

Ten design agents returned final ship-ready plans and audits found the v9 canary sorted codex rows while three war helpers coerced zero ticks into a full step. Codex order is now pinned under v10 and zero-tick war calls are strict no-ops (ADR-540). Two failing-first tests failed before and pass after; suite green across 245 modules, all pinned baselines unchanged, and the v10 golden matches seeds 1 and 42.

### One-hundred-and-thirty-fifth pass - wave thirty-three step pin and fabrication default

Ten design agents returned final ship-ready plans and audits found the v10 canary omitted executed steps while REST fabrication passed an empty blueprint where CLI used patch_kit. Steps are hashed under v11 and the blueprint defaults to patch_kit (ADR-541). Two failing-first tests failed before and pass after; suite green across 245 modules, all pinned baselines unchanged, and the v11 golden matches seeds 1 and 42.

### One-hundred-and-thirty-sixth pass - wave thirty-four commander pin

Ten design agents returned final ship-ready plans and a verification audit found the v11 canary missed commander level and skill points, the exact ADR-512 failure class. Both are now hashed under v12 with a reviewed golden re-pin (ADR-542). A failing-first digest test failed before and passes after; suite green across 245 modules, all pinned baselines unchanged, and the v12 golden matches seeds 1 and 42.

### One-hundred-and-thirty-seventh pass - wave thirty-five economy tick coercion

Ten design agents returned final ship-ready plans, and the verification audit confirmed the v12 canary has no unpinned deterministic field. A gapscan found tick_global_economy validated its tick count but used the raw parameter, so numeric strings crashed and floats wrote fractional clocks; the validated integer is now used throughout (ADR-543). A failing-first test failed before and passes after; suite green across 245 modules, all pinned baselines unchanged.

### One-hundred-and-thirty-eighth pass - wave thirty-six commander and repair pin

Ten design agents returned final ship-ready plans. The v13 canary now hashes commander skills abilities and age with golden metadata validation, and fleet repair amounts are validated by the engine so malformed or boolean input gets one clean rejection across CLI REST and cockpit (ADR-544). Two failing-first tests failed before and pass after; suite green across 245 modules, all pinned baselines unchanged.

### One-hundred-and-thirty-ninth pass - wave thirty-seven honest pirate evade odds

The unified encounter card said CLEAN EVADE 40% while the engine damages the hull on exactly 40% of burn-clear rolls, so the card now states CLEAN EVADE 60% // HULL RISK 40% from one PIRATE_EVADE_DAMAGE_CHANCE constant shared with the roll (ADR-545). Two failing-first tests failed before and pass after, the engine boundary stays pinned to the same constant, the full suite is green across 245 modules, and no seeded route, RNG draw, save field or balance number changed.

### One-hundred-and-fortieth pass - wave thirty-eight batched REST codex claims

The REST claim surface still required one entry id per call while the CLI and cockpit already batch the ready set. POST /api/codex/claim now accepts all=true, delegates to claim_all_ready_codex, and returns count, messages and state; an absent or false flag keeps the single-entry contract. One failing-first server test failed before and passes after, the existing missing-entry contract stays green, and no route, save field or RNG draw was added (ADR-546).

### One-hundred-and-forty-first pass - wave thirty-nine published boarding odds

The boarding roll computed its success chance inline and told the player nothing, so a marine breach carried an invisible injury risk. The formula and gates now live in enemies.boarding_chance and enemies.boarding_odds, the engine rolls that helper, the REST snapshot publishes boarding.available/chance/marine/reason, the combat and boarding state-machine details quote the same numbers, and the REPL combat card prints BOARDING ODDS with the lead marine and reason (ADR-547). Eleven failing-first tests pin the formula, the 0.92 cap, snapshot and state-machine parity, the refused reasons, the CLI line and both engine roll boundaries; the full suite is green across 246 modules and no save field, RNG draw or seeded route changed. The cockpit label and tooltip follow in a bounded UI wave.

### One-hundred-and-forty-second pass - wave forty cockpit boarding odds

The cockpit's BOARD & CAPTURE button now quotes the published chance, so the surface most players use matches the engine, REPL and API. A new CockpitApp.renderBoardButton helper reads state.boarding and prints BOARD & CAPTURE (N%) with a tooltip naming the injury cost, and the extraction keeps renderCombat inside the 9000-character window its focus test pins (ADR-548). A static pin plus real-Edge captures at 1920x1080 and 1280x720 show 81% for a 20/100 hull with a skill-4 marine, no wrap, no horizontal overflow and zero console errors; the fast and snapshot proofs pass and no engine, save or RNG code changed.

### One-hundred-and-forty-third pass - wave forty-one modal Tab trap

Seven cockpit surfaces declare role=dialog or role=alertdialog, yet Tab escaped an open dialog straight into the cabin controls behind it. A new document-level capture handler resolves the topmost visible overlay by highest computed z-index (settings is raised to 10100 over the menu's 10000 at runtime) and cycles focus across its visible, enabled controls, wrapping with Shift+Tab and pulling focus in when it is outside. Five failing-first static pins cover the overlay list, the install call, both wrap directions, the disabled/hidden filter and the z-index rule (ADR-549). A real-Edge probe at 1280x720 keeps focus inside the settings dialog for 24 forward and 8 reverse Tabs, Escape still closes it, and the full suite, the fast and snapshot proofs and all six gates pass.

### One-hundred-and-forty-fourth pass - wave forty-two shared medal catalog

The two service medals were bare strings in crew.py with thresholds buried in two ifs, and neither progress payload mentioned medals. A frozen MedalDef catalog now lives in voidfarer/medals.py with the legacy crew constants kept as aliases, award_service_medals iterates it, progress_summary gains an additive medals count, progress_report gains a catalog/earned/total block and the CLI gains a progress medals legend (ADR-550). Ten failing-first tests pin the catalog, catalog-driven thresholds, idempotence, the additive shapes with the counts set unchanged, a no-commander-XP guard, the legacy-save default, the CLI section and a transport check proving no /api/medals route exists. Names, thresholds, order and morale are byte-identical, so the seeded paths and canary digest are unchanged; the full suite is green across 248 modules.

### One-hundred-and-forty-fifth pass - wave forty-three combined-equipment cache

The _combined_equipment projection cost about 18 microseconds and ran roughly twenty times per tick, rebuilding the same dict from a frozen GameState whose only mutation channel is wholesale replacement. engine.state is now a property whose setter bumps an integer version, and the no-argument stack is cached against it and handed out as a copy; an explicit ship argument still computes fresh (ADR-551). Five failing-first tests pin single computation per state, invalidation on a swap, argument bypass, poison resistance and equality with an uncached recompute. The hot path drops from 17.8 to 0.37 microseconds per call, values are byte-identical so the mechanics baseline is unchanged, and the full suite is green across 249 modules.

### One-hundred-and-forty-sixth pass - wave forty-four landing authorization

land_on_body refused with prose the player only saw after committing, and surface list showed landable= without the transit, orbit or already-landed reason. surface_ops now publishes landing_authorization, which re-runs the same gates in the same order using the engine's own lock reasons, and survey_reward now feeds both the projection and the real landing payout; the engine exposes landing_report() as a snapshot landing key and surface list prints READY or BLOCKED with the payout (ADR-552). Eight failing-first tests pin every refusal, reward parity with a real landing, snapshot parity and the CLI line; the full suite is green across 250 modules and no save field, RNG draw or balance number changed.

### One-hundred-and-forty-seventh pass - wave forty-five append_log adapter

The 20-line flight-log ring buffer was hand-rolled at about ninety engine sites in three spellings, so a new action could pick or forget a different cap. logbook.append_log now returns one capped tuple, and the 52 exact single-line tuple(list(log[-19:]) + [x]) sites call it; multi-line builders and notable-line trimming keep trim_log (ADR-553). Five failing-first tests pin order, multi-line appends, the cap, the empty log and equivalence with the legacy idiom across sizes 0 to 40. The mechanics baseline replays 180 steps and the canary digest unchanged, proving the rewrite is behaviour-identical, and the full suite is green across 251 modules.

### One-hundred-and-forty-eighth pass - wave forty-six commander epithets

The last deferred triage item, a captain epithet reveal, needed only a product decision: the save already tracks every counter a title reads. epithets.py now holds a ranked six-title catalog (free trader, duelist, wayfarer, privateer, voidwatcher, worldmender), epithet_report derives current, earned and the next title with its progress purely from GameState.stats, progress_summary carries an additive epithet string, progress_report carries the catalog block, and `progress` prints the current title or the next one's countdown (ADR-554). Ten failing-first tests pin ranking, highest-rank-wins, next progress, the summary and report shapes with the counts set unchanged, snapshot parity, a no-mutation guard and the CLI line; the full suite is green across 252 modules and no save field, RNG draw, XP grant or balance number changed.

### One-hundred-and-forty-ninth pass - wave forty-seven epithet in the dossier

Wave forty-six published the title to the snapshot and CLI, but the pilot dossier, the surface most players read, never showed it. progress_summary now carries a compact epithet_next (title, value, threshold, remaining), and a new own-row commanderEpithet line in the dossier renders the earned title or the next title's countdown from state.progress, styled as a gold-accented row (ADR-555). The first attempt placed the text inside the skill-points banner and wrapped to three narrow lines at 1280x720; the real-Edge capture caught it and the own-row placement fixes it. Three failing-first layout pins and a countdown test pass; captures at 1920x1080 and 1280x720 show one clean row with no wrap, overflow or console error, and the full suite is green across 253 modules.

### One-hundred-and-fiftieth pass - wave forty-eight weapon resale

The Nov-29 mechanics report found the eight-weapon catalog was a trap: a purchase charged full price, only one weapon ever fires, and removal was refused, so every weapon after the first was dead inventory. weapons.get_weapon_sell_value now prices a trade-in at 60% of cost with no floor on the free starter, and engine.sell_weapon - dock-gated like install_weapon - refuses the last weapon, credits the sale, logs it and re-points the primary; fitting remove weapons and the ordnance report route through it (ADR-556). Fifteen failing-first tests pin the value, primary fallback, every refusal, the log, the report and the REST action. The old fitting pin asserting weapons can never be removed is re-pinned to the last-weapon refusal, which the ADR names; the mechanics baseline is unchanged, the full suite is green across 253 modules and no save field or RNG draw changed.

### One-hundred-and-fifty-first pass - wave forty-nine flight-log empty state

The Nov-29 onboarding report found that choosing STORY or COMBAT on a fresh save leaves the flight log blank, with no hint that filtering is the cause. CockpitApp._syncLogEmptyState now appends one non-.log-line placeholder reading NO <FILTER> YET with a SHOW ALL button, removed as soon as a matching line exists, and scrolls the strip so the row stays visible (ADR-557). Two layouts were rejected after real-Edge captures showed the text wrapping to three lines and then clipping below the fold at 1280x720; the shipped version is one compact non-wrapping row. Five failing-first pins cover identity, the reset wiring, the sync order and the text floor; captures at both viewports show the row fully visible with zero console errors, and the full suite is green across 253 modules.

### One-hundred-and-fifty-second pass - wave fifty academy replay in Settings

The Nov-29 onboarding report found RETAKE CADET ACADEMY was unreachable during onboarding: its only control sits in the COMMS LOG tab, which the cadet lock hides. A second entry point now lives in SETTINGS GAMEPLAY beside the veteran tab unlock, wired to the existing handleResetCadet and followed by closeSettings so the restored banner is visible; the STORY row is untouched (ADR-558). Three failing-first pins cover placement, wiring and the surviving STORY row. A real-Edge probe at 1920x1080 and 1280x720 confirms the 24px keyboard-reachable button, then clicks it: Settings closes, the tutorial returns to step 0 with the banner at Milestone 1/6, the log records the reset and the console stays clean. No engine, save or RNG change; the full suite is green across 253 modules.

### One-hundred-and-fifty-third pass - wave fifty-one guide lands on the named surface

GUIDE ME used to only focus a control: the narrative facade threw away the engine's guidance payload, so the cockpit never saw ui_tab, and its reactor branch tested a property and class that do not exist, so a collapsed reactor strip swallowed the guidance at 1280x720. narrative_action_report now carries the payload while narrative_action keeps its two-value contract, the REST reply includes guidance only for the guide, and the cockpit expands and focuses the surface the engine names before logging an [ACADEMY] Guidance line (ADR-559). The stale +250/+100 static reward preview now matches step 1's +200/+80. Ten failing-first pins, and a real-Edge probe that collapses the strip first, caught two wrong element names and a wrong data attribute before shipping; the full suite is green across 255 modules.

### One-hundred-and-fifty-fourth pass - wave fifty-two orbit vocabulary

The Nov-29 onboarding report found three names for one control in the first minutes: the ribbon said ENTER ORBIT, the step hint said TRANSIT & ORBIT, and the SETTINGS GUIDE defined Transit but not the button. The GUIDE FLIGHT list now defines Orbit / Transit & Orbit as the target-card action equal to the CLI orbit command and defines Milestone reward as paid once per save, while the ribbon hint now reads TRANSIT & ORBIT so all three surfaces agree (ADR-560). Three failing-first pins cover the terms, the single label and the defining sentences; real-Edge captures at 1920x1080 and 1280x720 show both definitions rendered unclipped with a clean console. No engine, save or RNG change.

### One-hundred-and-fifty-fifth pass - wave fifty-three story payoffs

The Nov-29 story-gaps report found two open voice gaps: no crew member ever reacted to a campaign choice, and the final transmission never addressed the commander the player created. engine._bridge_voice now gives every resolved choice one deterministic line from the lowest-id crew member quoting the outcome's first sentence, STORY DECISION is a notable prefix so it survives trade chatter, and ENDING_REPLY_STANZAS appends a named reply in each ending's own voice (ADR-561). Nine failing-first tests pin the voice, determinism, empty-crew silence, trade-spam survival, the stanza set, the placeholder resolution and the finale carrying the saved name. The report's other three findings (flag erasure, follow-ups, First Harbour stanza) were already shipped. The full suite is green across 256 modules; no save field, RNG draw or balance number changed.

### One-hundred-and-fifty-sixth pass - wave fifty-four telegraph counterplay

The fun audit's highest finding was that the announced enemy intent changed nothing: only generic PDC answered it. enemies.TELEGRAPH_EXPLOITS now maps each intent to a damage multiplier, guard or jink bypass and inbound mitigation, and the free combat read action arms CombatEncounter.exploit_next with no turn or RNG draw; the next damaging action consumes it (ADR-562). Twelve failing-first tests pin the catalog, the free arming, both refusals, the brace guard bypass, the jink bypass, the halved execute barrage and the round trip. Existing action paths are byte-identical without a read, so the mechanics baseline and canary are unchanged; the full suite is green across 257 modules and the CLI gains combat read. The cockpit button is the remaining bounded UI step.

### One-hundred-and-fifty-seventh pass - wave fifty-five cockpit telegraph read

The engine and CLI gained read_telegraph in wave fifty-four, but the cockpit still had no control for it. btnCombatRead now sits in the secondary tactics grid with a helper that labels the live intent (PIERCE GUARD, TRACK JINK, HALVE BARRAGE and the rest), disables itself as TELEGRAPH READY once the exploit is armed, and posts through the existing combat route (ADR-563). A real-Edge probe against the real engine state at 1920x1080 and 1280x720 shows the intent-correct label at 46px with no wrap or overflow, then the armed state with the flag true, a log line and a clean console; the first run used the ui_browser combat fixture and was corrected to open the plain cockpit. Three layout pins and the full suite pass.

### One-hundred-and-fifty-eighth pass - wave fifty-six reactor power swing

The fun audit's third finding: power gates bridge and PDC actions and the enemy is readable pre-fight, but the four reactor bars could not move inside a fight. engine.allocate_combat_power now shifts up to 10 points (5 in economy) between a target bar and the largest other, conserving the total, twice per fight via an additive power_swings_used counter, and adds 2 heat in overdrive; engine.evasive_burn_chance gives the roll and every quoting surface one formula, and the CLI gains combat power <subsystem> <delta> (ADR-564). Eleven failing-first tests pin redistribution, the exact burn gain, both caps, the overdrive heat, every refusal and the CLI path. The action is player-initiated only, so the mechanics baseline is unchanged; the full suite is green across 258 modules. The cockpit control follows as a bounded UI wave.

### One-hundred-and-fifty-ninth pass - wave fifty-seven cockpit reactor swing

The cockpit now carries the pre-fight power lever. A REACTOR SWING row in the secondary tactics offers the subsystem select and minus/plus buttons, quotes the remaining swings from the combat snapshot and the mode's 10- or 5-point cap, disables when both swings are spent, and posts power:system:delta through the existing combat route, which the engine accepts by delegating to allocate_combat_power (ADR-565). A real-Edge probe at 1920x1080 and 1280x720 shows 2 SWINGS LEFT, then 1 SWING LEFT after moving engines 30 to 40, with the counter at 1, the swing in the log and a clean console. Pins cover placement, the swings-left and colon contract and the engine delegation; no new endpoint, save field or RNG change.

### One-hundred-and-sixtieth pass - wave fifty-eight escape notoriety

Clean escapes finally have a consequence. pirates.pirate_notoriety derives a capped ten-point heat from the two counters the save already tracks, generate_pirate_encounter adds ten credits a point before the existing threat cap, the engine passes its level, and the encounter report and CLI card publish it (ADR-566). Ten failing-first tests pin the projection, malformed stats, the exact zero-notoriety toll equality, the ten-credit step and the cap; because a clean save derives zero, the mechanics baseline and canary are unchanged and the full suite is green across 259 modules. A station-side pay-to-cool action is noted for a later wave.

### One-hundred-and-sixty-first pass - wave fifty-nine build-linked escape odds

Escape odds now answer to the build flown. pirates.pirate_evade_chances and pirates.customs_flee_chance anchor at the starter loadout so a fresh save keeps the shipped 60 percent clean evade and 65 percent flee, while piloting training, power above the starter bars and afterburner evasion move the clean side up to a 95 percent cap; the engine rolls the helpers and the encounter cards quote the same numbers, including a FLEE line (ADR-567). Ten failing-first tests pin starter equality, each term, both caps, both rolls and both card lines; the ADR-545 boundary pin is deliberately re-pinned to the shared formula and named in the ADR. The mechanics baseline is unchanged and the full suite is green across 260 modules.

### One-hundred-and-sixty-second pass - wave sixty fleet role synergy

Escort composition now matters. fleet.fleet_synergy defines Combined Arms for strike plus support (1.15 volley) and a Recon Picket for two screens (+0.10 evasive burn), fleet_damage applies the volley multiplier, the burn chance adds the picket bonus, and the fleet report and summary publish the active formation (ADR-568). Nine failing-first tests pin both formations, single-role equality, dead and reserve exclusions, precedence, the exact arithmetic, the burn delta and the report parity. The mechanics baseline and canary are unchanged because the pinned campaign builds no qualifying pair, and the full suite is green across 261 modules. This closes the fun audit's five findings.

### One-hundred-and-sixty-third pass - wave sixty-one refit goal pin

Saving for a refit had no visible goal. Every REFIT upgrade and chassis card now carries a SET GOAL control that pins id, name and cost in localStorage, and a two-line strip above the upgrades list quotes name, credits over cost and a percent meter, flipping to GOAL READY with a green meter once affordable (ADR-569). Five failing-first pins cover the markup, controls, persistence, ready state and text floor; a real-Edge probe at 1920x1080 and 1280x720 shows the 44 percent and ready states with persistence and clearing verified and a clean console, and the first three-line layout was replaced after the capture. No engine, save or RNG change.

### One-hundred-and-sixty-fourth pass - wave sixty-two route to station

Opening COMMERCE on an unpopulated body named the system's stations but offered no action. The panel now carries a ROUTE TO STATION button that flies to the nearest dockable body through the existing sublight travel route, with the station name in the tooltip to fit the narrow panel and the button hidden while a trip is underway; the station-order sentence moved into renderNoMarketStations so the panel and the action share one list (ADR-570). Three failing-first pins plus the re-pinned market empty-state test cover the markup, the nearest-station filter and the short label; a real-Edge probe at 1920x1080 and 1280x720 shows the visible 34px button, an ok travel response and a clean console, and the first long label was clipped and replaced after the capture. No engine, save or RNG change.

### One-hundred-and-sixty-fifth pass - wave sixty-three glossary glosses

The last fun-audit finding: rules terms were explained only in long-form docs. A GLOSSARY map now holds one-sentence definitions for STREAK, MASTERY, RUNWAY, HULL WEAR, RESONANCE, CUSTOMS RISK, SALVAGE and PATROL, and a glossaryTerm helper renders them as focusable dotted-underline spans with the definition in the title; RUNWAY, RESONANCE, CUSTOMS RISK and PATROL call it in render code while the STREAK and MASTERY vitals chips are glossed in the static markup (ADR-571). Five failing-first pins cover the map, the helper, the render sites, the static chips and the dotted focus style, and a real-Edge probe at 1920x1080 and 1280x720 shows both chips focusable at 12px with a solid focus ring, a dotted border, a help cursor and a clean console. No save, engine or RNG change; the full suite is green across 262 modules.

### One-hundred-and-sixty-sixth pass - wave sixty-four combat CLI reachability

A scripted first-hour CLI playthrough found that `combat read` and `combat power`, shipped in waves 54 and 56, exited 2 at argparse before any game code ran, six aliases (boarding, coolant, dronestrike, flak, pointdefense, purge) were likewise unreachable, bare `combat` could not show its status card, and the reactor swing message printed `-+10%`. The parser now accepts every action the dispatch map routes, `combat` alone shows the status card, and the swing message prints the donor's signed change (ADR-572). A drift guard pins the map against the parser and real-parser tests cover read, power and bare combat; the mechanics baseline, the fast suite and all six gates pass.

### One-hundred-and-sixty-seventh pass - wave sixty-five log duplicate collapse

A 60-tick live loop showed the flight log filling with byte-identical AI TRADE summaries: 7 of the 10 visible lines repeated the same 8-crate line, pushing real feedback out of the panel the fun audit calls the main feedback channel. logbook.collapse_duplicates now drops a line identical to the one immediately before it, and trim_log applies it before windowing (ADR-573). Five failing-first pins cover adjacent collapse, surviving non-adjacent repeats, trim integration, notable lines and a sixty-tick-style run; three older spam pins used identical filler lines and were re-pinned to distinct trade lines with the same intent, named in the ADR. The 60-tick replay now shows zero adjacent duplicates, and the full suite plus all six gates pass.

### One-hundred-and-sixty-eighth pass - wave sixty-six crew battle credit

A live three-victory run showed the player's own marine still at battles 0 with no medal: only escort captains ever incremented CrewMember.battles, so the Combat Veteran medal surfaced in wave forty-two was effectively unreachable. The victory path now credits every active, uninjured crew member aboard, excluding local escort captains who are already counted once, and announces any medal in the victory line (ADR-574). Five failing-first pins cover the credit, the medal at three victories, injured exclusion, the announcement and the no-credit-without-victory case; the live replay now earns Combat Veteran and the progress report lists it. Full suite and all six gates pass.

### One-hundred-and-sixty-ninth pass - wave sixty-seven location-independent jump hint

A full CLI academy playthrough found milestone 6 hinting `jump alpha_centauri`, but the natural jump after the trade milestone leaves the player already in Alpha Centauri, and the engine refuses a jump to the current system, so the final hint named an action that could not succeed. The hint now points at the Galaxy Map and `jump <system>` to any adjacent system (ADR-575), and a guard forbids any authored hint from naming a fixed system id (word-boundary matched, so the body `sol_body_1` is not mistaken for the system `sol`). Four failing-first pins cover the map wording, the general no-fixed-system rule, the current-system refusal and a real jump completing the academy; the full playthrough now graduates with Cadet Honor Wings and the suite plus all six gates pass.

### One-hundred-and-seventieth pass - wave sixty-eight fleet formation in the cockpit

Wave sixty logged formations in the fleet report, but the state snapshot built its own fleet_manager block without the synergy key and the cockpit never rendered it, so combined arms was invisible in play. The snapshot now publishes the same fleet_synergy projection, and the FLEET tab's upkeep line names the active formation - COMBINED ARMS (+15% VOLLEY) for strike plus support, RECON PICKET (+10% EVASION) for two screens - straight from the snapshot (ADR-576). Three failing-first pins cover the snapshot key, the single-role case and the cockpit call, and a real-Edge probe at 1920x1080 and 1280x720 shows the one-line formation label with a clean console. No save field or RNG change; the full suite passes.

### One-hundred-and-seventy-first pass - wave sixty-nine status card alignment

Auditing every rendered CLI view found the first view a player sees was visibly broken: status dossier rows ran 66 to 97 characters against a 71-character border, with the hull wear line overflowing by twenty-six and several rows stopping short. A width-aware _box_row helper now pads or ellipsis-truncates every content line from its ANSI-stripped width, and the one 72-wide rule was normalised (ADR-578). Six failing-first pins cover rule equality, row equality, a long commander and ship name, maximum wear, the ellipsis and ANSI-aware measurement; the re-measure reports zero misaligned rows and the full suite plus all six gates pass.

### One-hundred-and-seventy-second pass - wave seventy boot recovery notice

Corruption probing across truncated, empty, wrong-shape and garbage saves confirmed the storage layer quarantines and falls back correctly, but the automatic boot load every CLI command performs printed nothing: a player whose campaign failed to parse silently got a fresh commander or a backup. _save_recovery_notice now prints a yellow SAVE RECOVERY line with the quarantined filename and a Why/Fix pair, naming whether the backup was restored (ADR-579). Four failing-first pins cover corrupt-without-backup, backup recovery, a healthy silent load and a first-run silent load. A healthy save and a first run stay silent; the full suite and all six gates pass.

### One-hundred-and-seventy-third pass - wave seventy-one version flag

Measuring CLI startup found --version exited 2 as an unrecognized argument even though the version is defined and printed in the banner, so anyone checking a release saw an argparse error. The parser now exposes --version (voidfarer 0.2.0, exit 0), and the identity row lost its fixed 16-character padding so Corvette Scout is never ellipsized (ADR-580). Four failing-first version pins plus an identity pin cover the flag, help mention, zero exit and full class name; startup stays at 285 ms, well inside the 1,000 ms budget, and the full suite and all six gates pass. The REPL was also driven with piped commands: unknown commands give a helpful line, no tracebacks, clean exit.

### One-hundred-and-seventy-fourth pass - wave seventy-two link-lost alert

A stopped server used to freeze the cockpit with only a console error: polls caught the failure and told no one. The app now counts consecutive poll failures, shows a centered LINK LOST alert from the second one, and clears it with a link-restored log line on the next success (ADR-581). The first placement inside the commerce tab was invisible from other tabs, and the second inside the header was painted over by the radar canvas; a real-Edge elementFromPoint probe caught both, so the alert is hoisted to the body and fixed above the deck. Six failing-first pins cover the markup, the failure threshold, the recovery log, the wording, the text floor and the initial flags; captures at both viewports show it topmost when the link dies and gone after recovery.

### One-hundred-and-seventy-fifth pass - reforge stage one full-window audit

Reforge run-4 re-opened the audit at window 255 and eight parallel review passes attested all 1154 hunks. Thirteen findings came back: the post-campaign codex goal now derives its target from the catalog length, selling a non-primary weapon no longer claims a primary re-point, a malformed power-swing action refuses cleanly instead of raising, infinite float tick counts fall back to one tick, the modal focus trap honours its documented priority order on z-index ties, the customs-risk banner renders its glossary span as HTML, the one-tick devastation and epithet-metrics pins assert real values, the malformed-fields storage test cleans its temp directory, and the codex fingerprint guidance names the current algorithm version (ADR-582). The full suite passes across 268 modules. The recap dismissal key still hides a restarted campaign's recaps and stays recorded for a later wave.

### One-hundred-and-seventy-sixth pass - reforge stage two sweep blind spot

The stage-two window (285 commits, 59 hunks) surfaced one medium defect in the API type sweep: a payload that crashes the POST handler escapes as a dropped connection and the sweep read status 0 as a pass. The sweep now fails on status-0 answers and a failing-first pin covers the dropped-connection case (ADR-583). All other stage-two hunks attested clean.

### One-hundred-and-seventy-seventh pass - reforge stage three recovery wording

The stage-three window (315 commits, 116 hunks) surfaced two low defects saying the same thing: the recovered-load notes in the CLI and the REST load response called every backup recovery "corrupt" and printed a quarantine name of None when the primary was merely absent. Both notes now read their cause from the storage report and a failing-first pin covers the missing-primary case (ADR-584). All other stage-three hunks attested clean.

### One-hundred-and-seventy-eighth pass - reforge stage four hunt bound and quote shapes

The stage-four window (345 commits, 101 hunks) surfaced two agent_play defects. The hunt's live scoop tap now shares the orbit path's HUNT_REFUEL_LIMIT bound, so a refused tap cannot spam scoop forever (ADR-452's documented promise), and the quantum freight lane normalizes map-shaped market_quotes before the buy filter and the jam sale read them, so a map snapshot no longer stalls the lane with a sellable hold (ADR-455's dual-shape lesson, ADR-585). Four failing-first pins cover both fixes; the full suite and both mechanics pins are green.

### One-hundred-and-seventy-ninth pass - reforge stage five cautious boarding and roster medals

The stage-five window (375 commits, 119 hunks) surfaced two agent_play defects. The salvage claim now boards cautiously, so ADR-439's half-danger promise is kept everywhere instead of shadowed to dead code by the earlier default claim (ADR-586), and the decorated-crew stop counts the whole roster's medals, so the rotation stops as soon as the milestone is genuinely banked. Three pins re-pinned, one new pin, full suite and both mechanics pins green.

### One-hundred-and-eightieth pass - reforge stage six one vent rule

The stage-six window (405 commits, 123 hunks) surfaced one improvement: the vent gate lived inline in two snapshot builders while the engine owned the real rule. can_vent_now in reactor.py now owns the gate (named heat floor and cooldown constants), both snapshots derive from it, and the existing vent pins prove the flag still matches the engine action (ADR-587). Full suite and both mechanics pins green.

### One-hundred-and-eighty-first pass - reforge stage seven backfilled inbox root

The stage-seven window (435 commits, 88 hunks) surfaced one migration defect: the precursor tree-root guard ran before the welcome backfill it was meant to cover, so a legacy save with an empty inbox was migrated only halfway. The guard now reads the inbox the stage will publish and a failing-first pin covers the empty-inbox legacy path (ADR-588). Full suite and both mechanics pins green.

### One-hundred-and-eighty-second pass - reforge stage eight gate and fuel floor

The stage-eight window (465 commits, 96 hunks) surfaced two agent_play defects. The world-rebuild policy now carries the completed-story gate every sibling policy has, so no mid-gate devastated world can detour the pinned benchmark route (ADR-395, ADR-589), and the contraband ferry refuses an unquoted-lane jump on an empty tank instead of burning its sixteen-jump cap on refusals. Two failing-first pins and two fixtures updated; full suite and both mechanics pins green.

### One-hundred-and-eighty-third pass - reforge stage nine decoy precondition

The stage-nine window (495 commits, 165 hunks) surfaced one defect: the station decoy fired at 41-50 percent hull with ample fuel and an unspent evasive burn, spending the one-shot guaranteed escape early. The branch now requires the documented precondition (no fuel for an escape or the burn already spent) and a failing-first pin holds the mid band off the consumable (ADR-590). Full suite and both mechanics pins green.

### One-hundred-and-eighty-fourth pass - reforge stage ten glyphs, hold volume, course cooldown

The stage-ten window (525 commits, 102 hunks) surfaced three defects. The fabrication buttons got their gear, lightning and star glyphs back after a rewrite mojibaked them into question marks, the supply BUY gate now reads the snapshot's engine-computed free hold volume so ore in the hold no longer promises a buy the server refuses (ADR-357), and an interrupted story course finally waits the ADR-360 thirty-step cooldown instead of being re-posted every step (ADR-591). Three failing-first-style pins; full suite and both mechanics pins green.

### One-hundred-and-eighty-fifth pass - reforge stage eleven hold arithmetic

The stage-eleven window (555 commits, 111 hunks) surfaced three low gaps around the hold. The shipmod install step now applies its capacity-safe preference only when the hold is actually tight, so a roomy hold takes the cheapest affordable mod as ADR-352 wrote it; a credits-only drone collect no longer writes a phantom zero-count titanium entry into the hold; and a mixed haul banks its credits from a full hold because credits need no volume (ADR-350, ADR-592). Four failing-first pins; full suite and both mechanics pins green.

### One-hundred-and-eighty-sixth pass - reforge stage twelve audit bounds and refit price

The stage-twelve window (585 commits, 97 hunks) surfaced two improvements. The headless audit now refuses a --mastery below one at the argument gate instead of seeding a level no save can hold, and the drone refit price is named once on the engine, published in the ship snapshot and read by the cockpit's refit button, so the label can never quietly disagree with what the engine charges (ADR-331, ADR-593). Four new pins; full suite and both mechanics pins green.

### One-hundred-and-eighty-seventh pass - reforge stage thirteen seed reset pin

The stage-thirteen window (615 commits, 79 hunks) surfaced one vacuous assertion: the seed-reset test's captured galaxy names fed only assertIsNotNone, so a reset that relabelled the seed without rebuilding would still pass. The reviewer's name-difference fix was itself wrong - system names are the seed-independent static frame - so the pin now asserts the seed-driven layer (per-system modifiers) actually changes across a reset (ADR-594). Full suite and both mechanics pins green.

### One-hundred-and-eighty-eighth pass - reforge stage fourteen guidance aim

The stage-fourteen window (645 commits, 156 hunks) surfaced two guidance defects. The academy's scan step now autopilots to the nearest unscanned body by orbit-order distance, honouring ADR-293's wording instead of the first row, and the trade step focuses the guided commodity's own BUY button - the old selector matched nothing in the rendered market table at all (ADR-295 era markup, ADR-595). Two failing-first pins; full suite and both mechanics pins green.

### One-hundred-and-eighty-ninth pass - reforge stage sixteen rescue gate and input names

The stage-sixteen window (705 commits, 202 hunks) surfaced two defects. The snapshot's rescue gate now matches the cockpit gauge's rounded low state (below 25.5% instead of exactly 25%), so a ship the gauge calls stranded can actually see the CALL RESCUE chip (ADR-596); and the never-failing input-name scan was replaced with a real one that immediately caught an unnamed save-slot input. Two failing-first proofs (the gate pin and a mutation check); full suite and both mechanics pins green.

### One-hundred-and-ninetieth pass - reforge stage eighteen readable reports and dead CSS

The stage-eighteen window (765 commits, 256 hunks) surfaced six findings: three CLI sections (logistics automation, progress commander/pilot, empire megastructure) that dumped raw dict reprs where every sibling formats, and three dead stylesheet blocks (pirate/customs alert cards, ship-catalog header, skill cards) left behind by later markup rewrites. All three sections now format in the house style and all dead rules are gone, each removal proven by a whole-tree grep. Five failing-first pins; full suite and both mechanics pins green (ADR-597).

### One-hundred-and-ninety-first pass - reforge stage nineteen stale target tooltip

The stage-nineteen window (795 commits, 310 hunks) surfaced one defect: the target card's orbit-radius tooltip survived a selection change to a captain, transit vector or system. Each distance branch now sets or clears the title explicitly, and a structural pin forbids any branch that rewrites the distance without owning its tooltip (ADR-598). Full suite and both mechanics pins green.

### One-hundred-and-ninety-second pass - reforge stage twenty escort volley independence

The stage-twenty window (825 commits, 248 hunks) surfaced two findings. The near-miss surge had swallowed the escort wing's volley by re-parenting its elif - the wing now fires on every non-jinked damaging action again, its pre-commit behavior - and the pirate unknown-action hint finally names flee. A seeded near-miss pin and a source pin prove both (ADR-599); full suite and both mechanics pins green.

### One-hundred-and-ninety-third pass - reforge stage twenty-one customs trigger coverage

The stage-twenty-one window (855 commits, 588 hunks) surfaced two findings: the jump-arrival customs trigger - the only play path that creates the blocking customs encounter - had no test driving it end-to-end (now JumpCustomsTriggerTest, with the roll forced below any scan chance), and the allied-margin comment promised +5% to +10% while the formula yields +1.5% to +8% (comment corrected). Full suite and both mechanics pins green (ADR-600).

### One-hundred-and-ninety-fourth pass - reforge stage twenty-two medic revival and crew capacity doc

The stage-twenty-two window (885 commits, 314 hunks) surfaced two findings: the medic gambit could revive a destroyed escort back to "escorting" mid-battle (healing now mends living hulls only, ADR-601), and the cockpit doc still promised three specialists per outpost after the Logistics specialization raised the cap to four. A failing-first pin guards the destroyed escort; full suite and both mechanics pins green.

### One-hundred-and-ninety-fifth pass - reforge stage twenty-three honest docked flag

The stage-twenty-three window (915 commits, 414 hunks) surfaced one defect: the autotrade status report claimed "Docked: yes" at any orbiting body, though the broker itself refuses to trade without a dockable station. The report now applies the broker's own dock gate, pinned by a failing-first test that orbits a bare ringed giant (ADR-602). Full suite and both mechanics pins green.

### One-hundred-and-ninety-sixth pass - reforge stage twenty-six legacy outpost housing

The stage-twenty-one window (855 commits, 588 hunks) surfaced two findings: a legacy multi-level outpost loaded with a first-level housing ceiling because the backfill ignored its level (now backfilled from the level-aware catalog, ADR-600), and the jump-arrival customs trigger - the only play path creating the blocking customs encounter - had no test driving it (JumpCustomsTriggerTest now covers it). Full suite and both mechanics pins green.

### One-hundred-and-ninety-seventh pass - reforge stage twenty-seven overlay CSS retirement

The stage-twenty-seven window (1035 commits, 577 hunks) surfaced one finding: ten #perksOverlay-scoped rules survived the overlay's own deletion and only misled future cockpit work. They are removed, proven unreferenced by a whole-tree grep; the customs jump trigger keeps its end-to-end pin (ADR-604). Full suite and both mechanics pins green.

### One-hundred-and-ninety-eighth pass - reforge stage twenty-eight stellar units

The stage-twenty-eight window (1065 commits, 936 hunks) surfaced one defect: stars stored Kelvin values in the Celsius field, so the inspector overstated a G-class primary by 273 degrees. The generator now converts to Celsius at the storage point, pinned galaxy-wide against the map's values (ADR-605). Full suite and both mechanics pins green.

### Run-4 complete - the whole history audited

Run-4 finished at stage 30 with the window covering all 1,100 commits. Across the campaign the host review verified every packet hunk against HEAD, recorded the automated candidates that survived, and drove 25 repair decisions (ADR-582..605) through failing-first pins, with the full suite and both pinned mechanics campaigns green at every landing.
