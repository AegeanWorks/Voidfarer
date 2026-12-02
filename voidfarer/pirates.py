"""Pirate bands, toll encounters, and deterministic raid generation."""

from __future__ import annotations

from dataclasses import dataclass
import random

from voidfarer.models import PirateEncounter, StarSystem


PIRATE_BANDS: tuple[dict[str, object], ...] = (
    {
        "name": "Red Meridian Corsairs",
        "ship_class": "Corsair Raider",
        "flavor": "A painted raider cuts across your bow, its cargo clamps already open.",
    },
    {
        "name": "Ashen Wake",
        "ship_class": "Grave Tender",
        "flavor": "A silent, radiation-scarred hull drifts into weapons range without a hail.",
    },
    {
        "name": "Scrapwing Syndicate",
        "ship_class": "Breaker Skiff",
        "flavor": "A swarm of welded skiffs fences your drive cone with magnetic grapples.",
    },
    {
        "name": "Black Lanterns",
        "ship_class": "Shadow Frigate",
        "flavor": "A frigate with no running lights locks a targeting beam to your reactor.",
    },
    {
        "name": "Orion Freebooters",
        "ship_class": "Freebooter Gunship",
        "flavor": "A gunship broadcasts a cheerful demand for your cargo and a toll for your life.",
    },
)

PIRATE_HAVENS: frozenset[str] = frozenset({"rift_station", "cygnus_x1", "golconda", "draco", "ashen"})

# Pirate tuning (Stage 3 balance: DATA the game reads).
PIRATE_HAVEN_BONUS = 0.20
TOLL_CAP_BY_THREAT: dict[int, int] = {1: 220, 2: 320, 3: 420, 4: 520, 5: 620}
# One burn-clear roll: below this the raider lands a parting shot, at or above it
# the burn is clean. The encounter card states both sides from this constant so a
# displayed odd can never drift from the roll (ADR-545).
PIRATE_EVADE_DAMAGE_CHANCE = 0.40

# Clean escapes accumulate a notoriety that raises the next toll: ten credits a point,
# capped at ten points, derived from counters the save already tracks (ADR-566).
NOTORIETY_CAP = 10
NOTORIETY_TOLL_PER_POINT = 10

# Escape odds answer to the captain's build (ADR-567). Anchored at the starter loadout
# (piloting 1, engines 30, sensors 25, no afterburners) so a fresh save sees exactly the
# shipped 60% clean evade and 65% customs flee; investment moves them from there.
PIRATE_EVADE_BASE_CLEAN = 1.0 - PIRATE_EVADE_DAMAGE_CHANCE
PIRATE_EVADE_SKILL_PER_LEVEL = 0.02
PIRATE_EVADE_POWER_PER_POINT = 0.0015
PIRATE_EVADE_CAP = 0.95
CUSTOMS_FLEE_BASE = 0.65
CUSTOMS_FLEE_SKILL_PER_LEVEL = 0.02
CUSTOMS_FLEE_SENSOR_PER_POINT = 0.0015
CUSTOMS_FLEE_CAP = 0.95
STARTER_ENGINES_POWER = 30
STARTER_SENSORS_POWER = 25


def pirate_evade_chances(
    piloting_level: int, engine_power: float, equipment_evasion: float = 0.0
) -> tuple[float, float]:
    """Clean-evade and hull-risk odds for a pirate burn, from the build actually flown.

    Returns ``(clean, risk)`` where ``clean + risk == 1``. Skill above level one,
    engine power above the starter 30% and afterburner evasion all raise the clean
    side; the cap keeps one in twenty burns dangerous.
    """
    clean = (
        PIRATE_EVADE_BASE_CLEAN
        + PIRATE_EVADE_SKILL_PER_LEVEL * max(0, int(piloting_level) - 1)
        + PIRATE_EVADE_POWER_PER_POINT * max(0.0, float(engine_power) - STARTER_ENGINES_POWER)
        + max(0.0, float(equipment_evasion))
    )
    clean = min(PIRATE_EVADE_CAP, clean)
    return clean, 1.0 - clean


def customs_flee_chance(piloting_level: int, sensor_power: float) -> float:
    """Chance a customs cordon burn succeeds, from piloting and sensor allocation."""
    chance = (
        CUSTOMS_FLEE_BASE
        + CUSTOMS_FLEE_SKILL_PER_LEVEL * max(0, int(piloting_level) - 1)
        + CUSTOMS_FLEE_SENSOR_PER_POINT * max(0.0, float(sensor_power) - STARTER_SENSORS_POWER)
    )
    return min(CUSTOMS_FLEE_CAP, chance)


def pirate_notoriety(stats: dict[str, object]) -> dict[str, object]:
    """Derived piracy heat: escapes plus smuggling runs, capped, with its toll price.

    No new save field and no RNG: the counters already exist, so the meter is stable
    across loads and every surface quotes the same number.
    """
    def _count(key: str) -> int:
        try:
            return max(0, int(stats.get(key, 0) or 0))
        except (TypeError, ValueError):
            return 0

    level = min(NOTORIETY_CAP, _count("pirates_evaded") + _count("smuggling_evaded"))
    return {
        "level": level,
        "cap": NOTORIETY_CAP,
        "toll_premium": level * NOTORIETY_TOLL_PER_POINT,
        "to_next": max(0, NOTORIETY_CAP - level),
        "wanted": level > 0,
    }


@dataclass(frozen=True)
class PirateRisk:
    chance: float
    reason: str


def pirate_risk(
    system: StarSystem,
    faction_standing: int,
    has_escort: bool = False,
    evasion: float = 0.0,
    patrol_escorts: int = 0,
    allied: bool = False,
    encounter_mult: float = 1.0,
) -> PirateRisk:
    """Risk of a pirate toll encounter in a system, before the engine RNG roll."""
    chance = 0.04
    reasons = []
    if system.id in PIRATE_HAVENS:
        chance += PIRATE_HAVEN_BONUS
        reasons.append("pirate haven")
    if system.faction.strip().lower() == "void corsairs":
        chance += 0.18
        reasons.append("corsair territory")
    if system.security < 0.30:
        chance += 0.14
        reasons.append("low security")
    if faction_standing <= -50:
        chance += 0.10
        reasons.append("hostile standing")
    if has_escort:
        chance *= 0.45
        reasons.append("escort screen")
    if patrol_escorts > 0:
        chance *= max(0.25, 1.0 - min(0.75, 0.12 * int(patrol_escorts)))
        reasons.append("patrol escort")
    if allied:
        chance *= 0.72
        reasons.append("allied patrol")
    # Silent Running promises fewer chance encounters; the reactor profile owns
    # the multiplier so the cockpit promise and the actual roll agree.
    if encounter_mult != 1.0:
        chance *= max(0.0, min(1.0, float(encounter_mult)))
        reasons.append("low-emission profile")
    chance *= max(0.20, 1.0 - max(0.0, min(0.90, evasion)))
    return PirateRisk(chance=max(0.01, min(0.75, chance)), reason=", ".join(reasons) or "routine traffic")


def generate_pirate_encounter(
    system: StarSystem,
    seed: int,
    threat_level: int = 1,
    standing: int = 0,
    notoriety: int = 0,
) -> PirateEncounter:
    """Build a deterministic pirate toll encounter for one jump or orbit.

    ``notoriety`` defaults to zero and adds ten credits a point before the existing
    threat cap, so a clean save sees the exact same tolls as before (ADR-566).
    """
    rng = random.Random(seed)
    band = rng.choice(PIRATE_BANDS)
    toll = int(90 + threat_level * 55 + max(0.0, 1.0 - system.security) * 260 + rng.randint(0, 90))
    toll += max(0, min(NOTORIETY_CAP, int(notoriety))) * NOTORIETY_TOLL_PER_POINT
    if standing <= -50:
        toll = int(toll * 1.35)
    cap = TOLL_CAP_BY_THREAT.get(max(1, int(threat_level)), 620)
    toll = min(toll, cap)
    return PirateEncounter(
        id=f"pirate_{system.id}_{seed % 100000}",
        band_name=str(band["name"]),
        ship_class=str(band["ship_class"]),
        system_id=system.id,
        system_name=system.name,
        toll_credits=max(45, toll),
        threat=max(1, threat_level),
        description=str(band["flavor"]),
        seed=seed,
    )
