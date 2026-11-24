"""The project's Phase 4 mechanics proof: campaign coverage plus invariant fuzz.

The 180-step campaign is deterministic, so the gate compares it against a committed
baseline: a mechanic family that disappears, a successful endpoint that starts being
refused, or a refusal spike fails the gate even though the route was still attempted
(ADR-462). Refresh the baseline with ``--write-baseline`` after an intentional change.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path
from typing import Optional, Sequence

PROJECT_DIR = Path(__file__).resolve().parent.parent
BASELINE_PATH = PROJECT_DIR / "tools" / "mechanics_baseline.json"
BASELINE_SCHEMA = 1
# A policy change may legitimately add a few refusals; a spike means a route regressed.
REFUSAL_ALLOWANCE = 8


def run_capture(label: str, command: list[str], timeout: int) -> tuple[bool, str, str]:
    """Run one proof command; return passed, a one-line summary and raw stdout."""
    try:
        completed = subprocess.run(
            command,
            cwd=str(PROJECT_DIR),
            capture_output=True,
            text=True,
            timeout=timeout,
            check=False,
        )
    except subprocess.TimeoutExpired:
        return False, f"{label}: timed out after {timeout}s", ""
    if completed.returncode != 0:
        tail = (completed.stderr or completed.stdout or "").strip().splitlines()
        detail = tail[-1] if tail else f"exit {completed.returncode}"
        return False, f"{label}: failed ({detail})", completed.stdout or ""
    summary = (completed.stdout or "").strip().splitlines()
    return True, f"{label}: {summary[0] if summary else 'ok'}", completed.stdout or ""


def load_baseline(path: Path) -> dict | None:
    """Read a committed baseline, or None when it is absent or unreadable."""
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    return data if isinstance(data, dict) and data.get("schema") == BASELINE_SCHEMA else None


def compare_baseline(report: dict, baseline: dict) -> list[str]:
    """Return every way the campaign report falls short of the pinned baseline."""
    problems: list[str] = []
    families = report.get("families") or {}
    for family, count in (baseline.get("families") or {}).items():
        current = int(families.get(family) or 0)
        if current == 0:
            problems.append(f"mechanic family '{family}' disappeared")
        elif current < int(count):
            problems.append(f"mechanic family '{family}' fell from {count} to {current}")
    succeeded = set(report.get("succeeded") or [])
    for path in baseline.get("succeeded") or []:
        if path not in succeeded:
            problems.append(f"endpoint {path} no longer succeeds")
    allowance = int(baseline.get("refusal_allowance") or 0)
    refusals = int(report.get("refusal_count") or 0)
    budget = int(baseline.get("refusal_count") or 0) + allowance
    if refusals > budget:
        problems.append(f"refusals rose to {refusals} (baseline budget {budget})")
    gaps = report.get("coverage_gaps") or []
    if gaps:
        problems.append(f"coverage gaps: {', '.join(gaps[:5])}")
    return problems


def build_baseline(report: dict) -> dict:
    """Normalise a campaign report into the committed baseline shape."""
    return {
        "schema": BASELINE_SCHEMA,
        "steps": int(report.get("steps") or 0),
        "seed": int(report.get("seed") or 0),
        "families": dict(sorted((report.get("families") or {}).items())),
        "succeeded": sorted(report.get("succeeded") or []),
        "attempted_count": int(report.get("attempted_count") or 0),
        "refusal_count": int(report.get("refusal_count") or 0),
        "refusal_allowance": REFUSAL_ALLOWANCE,
    }


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description=(
            "Run the mechanics proof: the 180-step campaign compared against its "
            "committed baseline, and a save-interleaved chaos fuzz; both must pass."
        ),
    )
    parser.add_argument("--steps", type=int, default=180,
                        help="Campaign coverage steps (default: 180)")
    parser.add_argument("--fuzz-actions", type=int, default=400,
                        help="Random actions in the invariant fuzz (default: 400)")
    parser.add_argument("--fuzz-seed", type=int, default=3,
                        help="Galaxy seed for the invariant fuzz (default: 3)")
    parser.add_argument("--baseline", default=str(BASELINE_PATH),
                        help="Committed baseline path (default: tools/mechanics_baseline.json)")
    parser.add_argument("--write-baseline", action="store_true",
                        help="Capture the current campaign as the new committed baseline")
    parser.add_argument("--json", action="store_true", help="Print the report as JSON")
    args = parser.parse_args(argv)
    if args.steps < 1 or args.fuzz_actions < 1:
        parser.error("--steps and --fuzz-actions must be >= 1")

    python = sys.executable
    baseline_path = Path(args.baseline)
    campaign = (
        "campaign",
        [python, "tools/ai_play.py", "--steps", str(args.steps), "--json"],
        300,
    )
    fuzz = (
        "fuzz",
        [
            python, "tools/chaos_fuzz.py",
            "--seed", str(args.fuzz_seed),
            "--actions", str(args.fuzz_actions),
            "--save-every", "100",
        ],
        300,
    )

    results = []
    ok = True
    passed, message, raw = run_capture(*campaign)
    report = None
    if passed:
        try:
            report = json.loads(raw)
        except ValueError:
            passed, message = False, "campaign: unreadable JSON report"
    if passed and isinstance(report, dict):
        message = (f"campaign: AI captain: {report.get('steps')} steps, "
                   f"{report.get('family_count')} mechanic families")
        if args.write_baseline:
            captured = build_baseline(report)
            baseline_path.write_text(json.dumps(captured, indent=2) + "\n", encoding="utf-8")
            message = (f"campaign: baseline written to {baseline_path} "
                       f"({captured['steps']} steps, {len(captured['families'])} families, "
                       f"{len(captured['succeeded'])} successes, {captured['refusal_count']} refusals)")
            results.append({"label": "campaign", "ok": True, "message": message})
            if args.json:
                print(json.dumps({"ok": True, "results": results}, indent=2))
            else:
                print("PASS " + message)
            return 0
        baseline = load_baseline(baseline_path)
        if baseline is None:
            passed = False
            message = (f"campaign: no usable baseline at {baseline_path}; "
                       "capture one with --write-baseline")
        elif int(report.get("steps") or 0) != int(baseline.get("steps") or 0):
            message += (f" (baseline skipped: {report.get('steps')} steps vs the pinned "
                        f"{baseline.get('steps')})")
        else:
            problems = compare_baseline(report, baseline)
            if problems:
                passed = False
                message = "campaign: baseline regressions: " + "; ".join(problems[:4])
            else:
                message += (f", baseline ok ({len(baseline.get('families') or {})} families, "
                            f"{len(baseline.get('succeeded') or [])} successes, "
                            f"{report.get('refusal_count')} refusals)")
    results.append({"label": "campaign", "ok": passed, "message": message})
    ok = ok and passed

    if ok:
        passed, message, _ = run_capture(*fuzz)
        results.append({"label": "fuzz", "ok": passed, "message": message})
        ok = ok and passed

    if args.json:
        print(json.dumps({"ok": ok, "results": results}, indent=2))
    else:
        for row in results:
            print(("PASS " if row["ok"] else "FAIL ") + row["message"])
        if not ok:
            print("Why: one of the mechanics proofs regressed, so the headless core no longer")
            print("     covers a mechanic or an invariant under random play.")
            print("Fix: run the failing command directly, reproduce the seed/step it prints,")
            print("     and add a failing test before changing the engine. If the change was")
            print("     intentional, refresh the baseline with --write-baseline.")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
