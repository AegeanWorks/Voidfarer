"""Commander epithets: earned service titles derived from counters already in the save.

A title is a pure projection over ``GameState.stats``: no save field, no RNG, no XP.
The highest-ranked earned title is the commander's current epithet, and the unearned
title with the lowest rank is the one the progress panel shows as next (ADR-554).
"""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any, Mapping


@dataclass(frozen=True)
class EpithetDef:
    """One service title: the tracked counter it reads and the threshold that grants it."""

    id: str
    title: str
    metric: str
    threshold: int
    rank: int
    blurb: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


EPITHET_CATALOG: tuple[EpithetDef, ...] = (
    EpithetDef(
        "free_trader", "Free Trader", "trades", 25, 1,
        "Twenty-five dockside trades under one hull.",
    ),
    EpithetDef(
        "duelist", "Duelist", "combat_victories", 5, 2,
        "Five hostile hulls broken in open combat.",
    ),
    EpithetDef(
        "wayfarer", "Wayfarer", "landings", 10, 3,
        "Ten worlds touched down on and walked.",
    ),
    EpithetDef(
        "privateer", "Privateer", "ships_captured", 2, 4,
        "Two enemy hulls taken prize instead of broken.",
    ),
    EpithetDef(
        "voidwatcher", "Voidwatcher", "anomalies_resolved", 3, 5,
        "Three anomalies read and closed by hand.",
    ),
    EpithetDef(
        "worldmender", "Worldmender", "worlds_rebuilt", 2, 6,
        "Two devastated worlds put back to work.",
    ),
)
EPITHET_BY_ID: dict[str, EpithetDef] = {entry.id: entry for entry in EPITHET_CATALOG}


def _value(stats: Mapping[str, Any], metric: str) -> int:
    try:
        return max(0, int(stats.get(metric, 0) or 0))
    except (TypeError, ValueError):
        return 0


def epithets_earned(stats: Mapping[str, Any]) -> tuple[EpithetDef, ...]:
    """Every title whose tracked counter has reached its threshold, in rank order."""
    return tuple(
        entry for entry in EPITHET_CATALOG if _value(stats, entry.metric) >= entry.threshold
    )


def commander_epithet(stats: Mapping[str, Any]) -> str | None:
    """The commander's current title, or None before the first service threshold."""
    earned = epithets_earned(stats)
    return earned[-1].title if earned else None


def epithet_report(stats: Mapping[str, Any]) -> dict[str, Any]:
    """Current title, the full earned list and the next title with its progress."""
    earned = epithets_earned(stats)
    earned_ids = {entry.id for entry in earned}
    pending = [entry for entry in EPITHET_CATALOG if entry.id not in earned_ids]
    next_entry = pending[0] if pending else None
    next_payload: dict[str, Any] | None = None
    if next_entry is not None:
        value = _value(stats, next_entry.metric)
        next_payload = {
            **next_entry.to_dict(),
            "value": value,
            "progress": round(min(1.0, value / next_entry.threshold), 3),
            "remaining": max(0, next_entry.threshold - value),
        }
    return {
        "catalog": [entry.to_dict() for entry in EPITHET_CATALOG],
        "current": earned[-1].to_dict() if earned else None,
        "earned": [entry.to_dict() for entry in earned],
        "next": next_payload,
        "total_earned": len(earned),
    }
