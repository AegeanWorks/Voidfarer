"""One shared service-medal catalog for awards, progress payloads and the cockpit.

The award path, the compact progress summary and the full progress report all read
these entries, so a medal's name, metric and threshold exist once (ADR-550). The
catalog is data only: no RNG, no XP and no save field.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any


@dataclass(frozen=True)
class MedalDef:
    """One service medal: the crew counter it reads and the threshold that awards it."""

    id: str
    name: str
    metric: str
    threshold: int
    description: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


MEDAL_CATALOG: tuple[MedalDef, ...] = (
    MedalDef(
        "combat_veteran",
        "Combat Veteran",
        "battles",
        3,
        "Awarded after three combat victories.",
    ),
    MedalDef(
        "deep_explorer",
        "Deep Explorer",
        "away_missions",
        5,
        "Awarded after five completed expeditions.",
    ),
)
MEDAL_BY_NAME: dict[str, MedalDef] = {medal.name: medal for medal in MEDAL_CATALOG}
MEDAL_BY_ID: dict[str, MedalDef] = {medal.id: medal for medal in MEDAL_CATALOG}
