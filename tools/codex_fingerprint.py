""""Fast codex identity canary for seeds 1 and 42 (ADR-512 class).

The 180-step mechanics gate pins coverage counts, not the 6,000-step codex
identity. A regression once cost seed 1 a codex entry while every commit gate
stayed green. This tool plays a short deterministic pair and fingerprints the
resulting stats; it is a developer pre-commit check, never a replacement for
tools/codex_sweep.py or a commit gate.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path
from typing import Any, Optional, Sequence

PROJECT_DIR = Path(__file__).resolve().parent.parent
if str(PROJECT_DIR) not in sys.path:
    sys.path.insert(0, str(PROJECT_DIR))

from tools.codex_sweep import play_seed  # noqa: E402

FAST_PAIR = (1, 42)
STEPS = 600
GOLDEN = Path(__file__).resolve().parent / "codex_fingerprint_golden.json"
ALGO = "sha256|voidfarer-codex-canary-v13"


def fingerprint(row: dict[str, Any]) -> str:
    """Canonical digest of one deterministic run; key order must not matter."""
    payload = {
        "seed": int(row.get("seed", 0)),
        "errors": int(row.get("errors", 0)),
        "refusals": int(row.get("refusals", 0)),
        "steps": int(row.get("steps", 0)),
        "stats": {str(k): v for k, v in sorted((row.get("stats") or {}).items())},
        "open": row.get("open") or [],
        "codex": [dict(entry) for entry in (row.get("codex") or [])],
        "claimed_ids": [str(value) for value in (row.get("claimed_ids") or [])],
        "commander_xp": int(row.get("commander_xp") or 0),
        "pilot_xp": int(row.get("pilot_xp") or 0),
        "pilot_level": int(row.get("pilot_level") or 0),
        "pilot_talent_points": int(row.get("pilot_talent_points") or 0),
        "pilot_specializations": [str(spec) for spec in (row.get("pilot_specializations") or [])],
        "commander_next_xp": int(row.get("commander_next_xp") or 0),
        "commander_level": int(row.get("commander_level") or 0),
        "commander_skill_points": int(row.get("commander_skill_points") or 0),
        "commander_skills": {str(k): int(v) for k, v in sorted((row.get("commander_skills") or {}).items())},
        "commander_abilities": [str(a) for a in (row.get("commander_abilities") or [])],
        "commander_age": int(row.get("commander_age") or 0),
        "pilot_next_xp": int(row.get("pilot_next_xp") or 0),
    }
    raw = json.dumps(payload, sort_keys=True, separators=(",", ":"), ensure_ascii=True)
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()


def measure(static_dir: Path) -> dict[str, Any]:
    results: dict[str, Any] = {}
    for seed in FAST_PAIR:
        row = play_seed(seed, STEPS, static_dir)
        results[str(seed)] = {
            "fingerprint": fingerprint(row),
            "completed": row["completed"],
            "total": row["total"],
            "open": row["open"],
            "errors": row["errors"],
            "refusals": row["refusals"],
            "codex": row.get("codex") or [],
            "claimed_ids": row.get("claimed_ids") or [],
            "commander_xp": int(row.get("commander_xp") or 0),
            "pilot_xp": int(row.get("pilot_xp") or 0),
            "pilot_level": int(row.get("pilot_level") or 0),
            "pilot_talent_points": int(row.get("pilot_talent_points") or 0),
            "pilot_specializations": row.get("pilot_specializations") or [],
            "commander_next_xp": int(row.get("commander_next_xp") or 0),
            "commander_level": int(row.get("commander_level") or 0),
            "commander_skill_points": int(row.get("commander_skill_points") or 0),
            "commander_skills": row.get("commander_skills") or {},
            "commander_abilities": row.get("commander_abilities") or [],
            "commander_age": int(row.get("commander_age") or 0),
            "pilot_next_xp": int(row.get("pilot_next_xp") or 0),
        }
    return {
        "schema": 1,
        "tool": "codex_fingerprint",
        "fingerprint_algo": ALGO,
        "seeds": list(FAST_PAIR),
        "steps": STEPS,
        "results": results,
    }


def can_use_golden(golden: dict[str, Any]) -> tuple[bool, str]:
    """A golden from an older algorithm must be deliberately re-reviewed."""
    if golden.get("fingerprint_algo") != ALGO:
        return False, f"golden uses algorithm {golden.get('fingerprint_algo')!r}, expected {ALGO!r}"
    if golden.get("steps") != STEPS or list(golden.get("seeds") or []) != list(FAST_PAIR):
        return False, f"golden metadata mismatch: steps {golden.get('steps')}, seeds {golden.get('seeds')}"
    return True, ""


def can_write_golden(measured: dict[str, Any], existing: dict[str, Any] | None, force: bool = False) -> tuple[bool, str]:
    """A golden may only be recorded from a clean run, and never silently over an old pin."""
    errored = [seed for seed, row in measured["results"].items() if row["errors"]]
    if errored:
        return False, f"engine errors on seeds {errored}; record a golden only from a clean run"
    if existing is not None and not force:
        return False, "existing golden requires a reviewed diff and explicit --force confirmation"
    return True, ""


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write-golden", action="store_true",
                        help="Record the current run as the golden fingerprint")
    parser.add_argument("--force", action="store_true",
                        help="Replace an existing golden after a reviewed algorithm or identity change")
    parser.add_argument("--json", action="store_true", help="Print the measured report")
    args = parser.parse_args(argv)

    measured = measure(PROJECT_DIR / "voidfarer" / "static")
    if args.write_golden:
        existing = json.loads(GOLDEN.read_text(encoding="utf-8")) if GOLDEN.exists() else None
        ok, reason = can_write_golden(measured, existing, args.force)
        if not ok:
            print(f"Why: {reason}.")
            print("Fix: reproduce a clean run and record an reviewed change explicitly; never re-pin to hide drift.")
            return 1
        GOLDEN.write_text(json.dumps(measured, indent=2) + "\n", encoding="utf-8")
        print(f"[OK] golden fingerprint written to {GOLDEN.name}")
        return 0
    if not GOLDEN.exists():
        print("Why: no golden fingerprint exists.")
        print("Fix: review a clean run, then run python tools/codex_fingerprint.py --write-golden")
        return 2
    golden = json.loads(GOLDEN.read_text(encoding="utf-8"))
    usable, reason = can_use_golden(golden)
    if not usable:
        print(f"Why: {reason}.")
        print(f"Fix: review a clean {ALGO} run and re-record with --write-golden --force; never silently re-pin.")
        return 2
    drifted = [
        seed for seed, row in measured["results"].items()
        if row["fingerprint"] != golden.get("results", {}).get(seed, {}).get("fingerprint")
    ]
    # At 600 steps the fast pair deliberately has open codex entries; they are
    # informational. Only engine errors and fingerprint drift fail the canary.
    errored = [
        seed for seed, row in measured["results"].items() if row["errors"]
    ]
    if args.json:
        print(json.dumps(measured, indent=2))
    if drifted or errored:
        print(f"Why: codex identity drifted on seeds {drifted or 'none'}; errors/open on {errored or 'none'}.")
        print("Fix: reproduce with python tools/codex_sweep.py --seeds <n>, add a failing test,")
        print("    and only then record a reviewed golden via --write-golden.")
        return 1
    print(f"OK: fast-pair codex fingerprint matches for seeds {', '.join(map(str, FAST_PAIR))}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
