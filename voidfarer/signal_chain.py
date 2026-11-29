"""The Precursor signal chain: an opt-in investigation thread across anomalies.

Three deep investigative choices, one on each of three Precursor-linked anomaly
types, recover a fragment of an ancient transmission. The fragments are pure
narrative continuity: they never spawn a blocking encounter, never change the
random stream and never alter an existing anomaly reward. What they add is a
reason to seek those choices and a payoff when the third arrives.

Everything here is deterministic and stdlib-only. The chain lives in
GameState.signal_chain with an empty default, so an old save loads cleanly.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from voidfarer.models import (
    SIGNAL_CHAIN_LENGTH,
    SIGNAL_FRAGMENT_IDS,
    GameState,
    SignalChainState,
)

CHAIN_ID = "precursor_signal"
CHAIN_TITLE = "THE PRECURSOR SIGNAL"

COMPLETION_CREDITS = 1500
COMPLETION_CARGO: dict[str, int] = {"xenoliths": 2}
COMPLETION_LOG = (
    "[STORY] SIGNAL CHAIN COMPLETE: the three fragments lock into a route to the First "
    "Harbour. The Choir opens its archives to a captain who listened."
)


@dataclass(frozen=True)
class SignalFragment:
    """One recoverable fragment and the anomaly choice that yields it."""

    id: str
    numeral: str
    title: str
    anomaly_id: str
    choice_id: str
    source_title: str
    transcript: str


FRAGMENTS: tuple[SignalFragment, ...] = (
    SignalFragment(
        id="beacon_cipher",
        numeral="I",
        title="THE BEACON CIPHER",
        anomaly_id="derelict_cruiser",
        choice_id="download_logs",
        source_title="Derelict Dreadnought Beacon",
        transcript=(
            "The black box holds no ship log. It repeats a nine-beat pulse in "
            "Precursor primes, keyed to a coordinate no chart admits exists. "
            "Your sensors answer, and the pulse answers back."
        ),
    ),
    SignalFragment(
        id="lattice_index",
        numeral="II",
        title="THE LATTICE INDEX",
        anomaly_id="precursor_library",
        choice_id="library_decrypt",
        source_title="Precursor Data Library",
        transcript=(
            "The index calls the pulse a waypoint, not a warning: one of nine "
            "markers left to guide a vessel home after the stars went dark. "
            "Three gates are listed. Two are still listening."
        ),
    ),
    SignalFragment(
        id="vault_key",
        numeral="III",
        title="THE VAULT KEY",
        anomaly_id="precursor_crypt_vault",
        choice_id="harmonic_decrypt",
        source_title="Precursor Crypt Relic Vault",
        transcript=(
            "The vault holds the final harmonic. The fragments lock into a "
            "course through the Hollow Between to the First Harbour. The signal "
            "was never a warning. It was an invitation."
        ),
    ),
)

assert len(FRAGMENTS) == SIGNAL_CHAIN_LENGTH
assert tuple(fragment.id for fragment in FRAGMENTS) == SIGNAL_FRAGMENT_IDS


@dataclass(frozen=True)
class ChainUpdate:
    """The additive result of one successful investigative resolution."""

    chain: SignalChainState
    logs: tuple[str, ...]
    reward_credits: int = 0
    reward_cargo: dict[str, int] | None = None
    just_completed: bool = False


def fragment_for(anomaly_id: str, choice_id: str) -> SignalFragment | None:
    """Return the fragment this anomaly choice would recover, if any."""
    return next(
        (
            fragment for fragment in FRAGMENTS
            if fragment.anomaly_id == anomaly_id
            and fragment.choice_id == choice_id
        ),
        None,
    )


def fragment_for_anomaly(anomaly_id: str) -> SignalFragment | None:
    return next(
        (fragment for fragment in FRAGMENTS if fragment.anomaly_id == anomaly_id),
        None,
    )


def chain_report(state: GameState) -> dict[str, Any]:
    """Public, JSON-safe progress report for the CLI, REST and cockpit."""
    chain = state.signal_chain
    found = set(chain.fragments)
    rows = [
        {
            "id": fragment.id,
            "numeral": fragment.numeral,
            "title": fragment.title,
            "source_title": fragment.source_title,
            "found": fragment.id in found,
            "transcript": fragment.transcript if fragment.id in found else "",
        }
        for fragment in FRAGMENTS
    ]
    next_fragment = next((f for f in FRAGMENTS if f.id not in found), None)
    target = "golconda" if "golconda" in state.systems else ""
    bodies = state.systems[target].bodies if target else ()
    arrived = bool(target and target in state.visited_systems)
    surveyed = bool(bodies) and all(body.scan_completed for body in bodies)
    expedition_state = (
        "locked" if not chain.completed or not target
        else "done" if arrived and surveyed
        else "underway" if arrived
        else "open"
    )
    return {
        "id": CHAIN_ID,
        "title": CHAIN_TITLE,
        "total": len(FRAGMENTS),
        "count": len(found),
        "completed": chain.completed,
        "harbour_ready": chain.completed,
        "harbour_system_id": "first_harbour" if chain.completed else "",
        "expedition": {
            "state": expedition_state,
            "target_system_id": target,
            "surveyed": surveyed,
        },
        "fragments": rows,
        "next_hint": (
            "Investigate the " + next_fragment.source_title + " with a deep scan."
            if next_fragment
            else "All fragments recovered - the route to the First Harbour is open."
        ),
    }


def anomaly_detail(state: GameState, anomaly_id: str) -> str:
    """A one-line progress hint for the existing encounter card detail slot."""
    chain = state.signal_chain
    progress = "PRECURSOR SIGNAL " + str(len(chain.fragments)) + "/" + str(len(FRAGMENTS))
    fragment = fragment_for_anomaly(anomaly_id)
    if fragment is None:
        if not chain.fragments:
            return ""
        return progress + " // deep investigation may advance the chain"
    if fragment.id in chain.fragments:
        return progress + " // " + fragment.numeral + " already recovered"
    return (
        progress + " // this choice recovers "
        + fragment.numeral + " " + fragment.title
    )


def apply_chain_choice(
    chain: SignalChainState, anomaly_id: str, choice_id: str
) -> ChainUpdate | None:
    """Advance the chain after a successful anomaly resolution.

    Returns None for every ordinary choice and for a fragment already held, so
    calling this on every anomaly resolution is safe and idempotent.
    """
    fragment = fragment_for(anomaly_id, choice_id)
    if fragment is None:
        return None
    found = set(chain.fragments)
    if fragment.id in found:
        return None
    fragments = chain.fragments + (fragment.id,)
    just_completed = len(fragments) == len(FRAGMENTS)
    logs = [
        "[STORY] SIGNAL FRAGMENT " + fragment.numeral + ": " + fragment.title
        + " - " + fragment.transcript
    ]
    return ChainUpdate(
        chain=SignalChainState(fragments=fragments, completed=just_completed),
        logs=(tuple(logs) + (COMPLETION_LOG,)) if just_completed else tuple(logs),
        reward_credits=COMPLETION_CREDITS if just_completed else 0,
        reward_cargo=dict(COMPLETION_CARGO) if just_completed else {},
        just_completed=just_completed,
    )
