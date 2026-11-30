"""Prove the codex claim across galaxy seeds: play each seed headlessly and grade it.

The campaign log and README say every benchmark seed closes all 62 codex entries at the
runaway guard (6,000 steps). This tool makes that claim reproducible with one command
instead of ad-hoc probes: it starts an in-process cockpit server per seed, plays the AI
captain, evaluates the codex and fails if any seed leaves an entry open.
"""

from __future__ import annotations

import argparse
import json
import sys
import tempfile
import threading
from pathlib import Path
from typing import Optional, Sequence

PROJECT_DIR = Path(__file__).resolve().parent.parent
if str(PROJECT_DIR) not in sys.path:
    sys.path.insert(0, str(PROJECT_DIR))

from voidfarer.agent_play import AiCaptain, ApiClient  # noqa: E402
from voidfarer.codex import STATS_ORDER, evaluate_codex  # noqa: E402
from voidfarer.engine import SimulationEngine  # noqa: E402
from voidfarer.server import ThreadedHTTPServer, VoidFarerHandler  # noqa: E402
from voidfarer.storage import StorageManager  # noqa: E402

DEFAULT_SEEDS = "1,2,6,8,11,42"


def play_seed(seed: int, steps: int, static_dir: Path) -> dict:
    """Play one seed against an in-process server and grade its codex."""
    with tempfile.TemporaryDirectory() as temp_dir:
        engine = SimulationEngine(seed=seed)
        engine.allow_decision_events = True
        VoidFarerHandler.engine = engine
        VoidFarerHandler.storage = StorageManager(temp_dir)
        VoidFarerHandler.static_dir = static_dir
        server = ThreadedHTTPServer(("127.0.0.1", 0), VoidFarerHandler)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            captain = AiCaptain(ApiClient(port=server.server_port), seed=seed)
            report = captain.play(steps=steps)
        finally:
            server.shutdown()
            server.server_close()
            thread.join(timeout=2.0)
        records = evaluate_codex(engine.state)
        stats = {key: engine.state.stats.get(key, 0) for key in STATS_ORDER}
    open_rows = [
        {"id": row["id"], "metric": row["metric"], "value": row["value"], "target": row["target"]}
        for row in records if not row["completed"]
    ]
    # Full per-entry identity for the canary: counts alone cannot see a
    # reward or target edit on an already-completed codex entry (ADR-523).
    codex_rows = [
        {
            "id": row["id"], "metric": row["metric"], "value": row["value"],
            "target": row["target"], "completed": row["completed"],
            "claimed": row["claimed"], "reward_credits": row["reward_credits"],
            "reward_xp": row["reward_xp"],
            "claimed_date": row["claimed_date"],
        }
        for row in records
    ]
    return {
        "seed": seed,
        "steps": report["steps"],
        "errors": report["error_count"],
        "refusals": report["refusal_count"],
        "completed": len(records) - len(open_rows),
        "total": len(records),
        "open": open_rows,
        "stats": stats,
        "codex": codex_rows,
        "claimed_ids": [str(entry_id) for entry_id in engine.state.codex.claimed],
        "commander_xp": int(engine.state.character.xp),
        "pilot_xp": int(engine.state.ship.mastery.xp),
        "pilot_level": int(engine.state.ship.mastery.level),
        "pilot_talent_points": int(engine.state.ship.mastery.talent_points),
        "pilot_specializations": [str(spec) for spec in engine.state.ship.mastery.specializations],
        "commander_next_xp": int(engine.state.character.next_level_xp),
        "commander_level": int(engine.state.character.level),
        "commander_skill_points": int(engine.state.character.skill_points),
        "commander_skills": {str(k): int(v) for k, v in sorted(engine.state.character.skills.items())},
        "commander_abilities": [str(a) for a in engine.state.character.abilities],
        "commander_age": int(engine.state.character.age),
        "pilot_next_xp": int(engine.state.ship.mastery.next_level_xp),
    }


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description=(
            "Play galaxy seeds headlessly and fail if any codex entry stays open. "
            "The benchmark seeds close all 62 entries at the 6,000-step guard."
        ),
    )
    parser.add_argument("--seeds", default=DEFAULT_SEEDS,
                        help=f"Comma-separated seeds (default: {DEFAULT_SEEDS})")
    parser.add_argument("--steps", type=int, default=AiCaptain.MAX_STEPS,
                        help=f"Steps per seed (default: {AiCaptain.MAX_STEPS})")
    parser.add_argument("--json", action="store_true", help="Print the raw report as JSON")
    args = parser.parse_args(argv)
    if args.steps < 1:
        parser.error("--steps must be >= 1")
    try:
        seeds = [int(part) for part in args.seeds.split(",") if part.strip()]
    except ValueError:
        parser.error("--seeds must be comma-separated integers")
    if not seeds:
        parser.error("--seeds must list at least one seed")

    static_dir = PROJECT_DIR / "voidfarer" / "static"
    results = [play_seed(seed, args.steps, static_dir) for seed in seeds]
    ok = all(row["completed"] == row["total"] and row["errors"] == 0 for row in results)

    if args.json:
        print(json.dumps({"ok": ok, "results": results}, indent=2))
        return 0 if ok else 1

    for row in results:
        status = "complete" if row["completed"] == row["total"] else "OPEN"
        print(
            f"seed {row['seed']:>3}: {row['completed']}/{row['total']} codex {status}, "
            f"{row['errors']} errors, {row['refusals']} refusals, {row['steps']} steps"
        )
        for entry in row["open"]:
            print(f"    left: {entry['id']:<20} {entry['metric']:<22} "
                  f"{entry['value']}/{entry['target']}")
    if not ok:
        print("Why: a codex entry stayed open or a run recorded an engine error, so the")
        print("     campaign claim in the log no longer holds for these seeds.")
        print("Fix: reproduce the printed seed with python tools/ai_play.py --seed <n>,")
        print("     then add a failing test before changing the policy.")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
