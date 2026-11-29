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
LIFECYCLE_BASELINE_PATH = PROJECT_DIR / "tools" / "mechanics_lifecycle_baseline.json"
LIFECYCLE_STEPS = 2000
# --full widens the invariant sweep to two galaxies; the commit gate keeps one seed and
# 400 actions so its time budget is unchanged (ADR-479).
FULL_FUZZ_SEEDS = (3, 11)
FULL_FUZZ_ACTIONS = 1000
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
    pinned_errors = int(baseline.get("error_count") or 0)
    errors = int(report.get("error_count") or 0)
    if errors > pinned_errors:
        problems.append(f"engine errors rose to {errors} (baseline {pinned_errors})")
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
        "error_count": int(report.get("error_count") or 0),
    }


def run_campaign(steps: int, timeout: int = 300) -> tuple[bool, str, dict | None]:
    """Run the AI captain for ``steps`` steps; return passed, summary and report."""
    passed, message, raw = run_capture(
        "campaign",
        [sys.executable, "tools/ai_play.py", "--steps", str(steps), "--json"],
        timeout,
    )
    if not passed:
        return False, message, None
    try:
        report = json.loads(raw)
    except ValueError:
        return False, "campaign: unreadable JSON report", None
    if not isinstance(report, dict):
        return False, "campaign: unexpected JSON report", None
    label = "lifecycle" if steps != 180 else "campaign"
    summary = (f"{label}: AI captain: {report.get('steps')} steps, "
               f"{report.get('family_count')} mechanic families")
    return True, summary, report


def evaluate_campaign(label: str, steps: int, baseline_path: Path, write: bool) -> dict:
    """Run one campaign and either pin or compare it; return one result row."""
    passed, message, report = run_campaign(steps)
    if not passed or report is None:
        return {"label": label, "ok": False, "message": message}
    if write:
        captured = build_baseline(report)
        baseline_path.write_text(json.dumps(captured, indent=2) + "\n", encoding="utf-8")
        message = (f"{label}: baseline written to {baseline_path} "
                   f"({captured['steps']} steps, {len(captured['families'])} families, "
                   f"{len(captured['succeeded'])} successes, {captured['refusal_count']} refusals)")
        return {"label": label, "ok": True, "message": message}
    baseline = load_baseline(baseline_path)
    if baseline is None:
        return {"label": label, "ok": False,
                "message": (f"{label}: no usable baseline at {baseline_path}; "
                            "capture one with --write-baseline")}
    if int(report.get("steps") or 0) != int(baseline.get("steps") or 0):
        message += (f" (baseline skipped: {report.get('steps')} steps vs the pinned "
                    f"{baseline.get('steps')})")
        return {"label": label, "ok": True, "message": message}
    problems = compare_baseline(report, baseline)
    if problems:
        return {"label": label, "ok": False,
                "message": f"{label}: baseline regressions: " + "; ".join(problems[:4])}
    message += (f", baseline ok ({len(baseline.get('families') or {})} families, "
                f"{len(baseline.get('succeeded') or [])} successes, "
                f"{report.get('refusal_count')} refusals)")
    return {"label": label, "ok": True, "message": message}


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description=(
            "Run the mechanics proof: the 180-step campaign compared against its "
            "committed baseline, and a save-interleaved chaos fuzz; both must pass. "
            "Pass --full to add the 2,000-step lifecycle campaign and its own baseline."
        ),
    )
    parser.add_argument("--steps", type=int, default=180,
                        help="Campaign coverage steps (default: 180)")
    parser.add_argument("--full", action="store_true",
                        help="Also run the 2,000-step lifecycle campaign (slower release check)")
    parser.add_argument("--lifecycle-steps", type=int, default=LIFECYCLE_STEPS,
                        help=f"Lifecycle campaign steps for --full (default: {LIFECYCLE_STEPS})")
    parser.add_argument("--fuzz-actions", type=int, default=None,
                        help="Random actions in the invariant fuzz (default: 400, or 1000 with --full)")
    parser.add_argument("--fuzz-seed", type=int, default=None,
                        help="Galaxy seed for the invariant fuzz (default: 3, or 3 and 11 with --full)")
    parser.add_argument("--baseline", default=str(BASELINE_PATH),
                        help="Committed baseline path (default: tools/mechanics_baseline.json)")
    parser.add_argument("--lifecycle-baseline", default=str(LIFECYCLE_BASELINE_PATH),
                        help=("Lifecycle baseline path for --full "
                              "(default: tools/mechanics_lifecycle_baseline.json)"))
    parser.add_argument("--write-baseline", action="store_true",
                        help="Capture the current campaign as the new committed baseline "
                             "(with --full, captures both baselines)")
    parser.add_argument("--json", action="store_true", help="Print the report as JSON")
    args = parser.parse_args(argv)
    if args.steps < 1 or args.lifecycle_steps < 1:
        parser.error("--steps and --lifecycle-steps must be >= 1")
    if args.fuzz_actions is not None and args.fuzz_actions < 1:
        parser.error("--fuzz-actions must be >= 1")

    # The release check widens the invariant sweep instead of repeating the commit
    # gate's single seed; an explicit flag always wins (ADR-479).
    fuzz_actions = args.fuzz_actions if args.fuzz_actions is not None else (
        FULL_FUZZ_ACTIONS if args.full else 400
    )
    fuzz_seeds = [args.fuzz_seed] if args.fuzz_seed is not None else (
        list(FULL_FUZZ_SEEDS) if args.full else [3]
    )

    baseline_path = Path(args.baseline)
    lifecycle_path = Path(args.lifecycle_baseline)

    if args.write_baseline:
        results = [evaluate_campaign("campaign", args.steps, baseline_path, True)]
        ok = results[0]["ok"]
        if args.full:
            results.append(evaluate_campaign("lifecycle", args.lifecycle_steps,
                                             lifecycle_path, True))
            ok = ok and results[-1]["ok"]
        print(json.dumps({"ok": ok, "results": results}, indent=2) if args.json else
              "\n".join(("PASS " if row["ok"] else "FAIL ") + row["message"]
                         for row in results))
        return 0 if ok else 1

    results = [evaluate_campaign("campaign", args.steps, baseline_path, False)]
    ok = results[0]["ok"]
    if ok and args.full:
        results.append(evaluate_campaign("lifecycle", args.lifecycle_steps,
                                         lifecycle_path, False))
        ok = ok and results[-1]["ok"]
    if ok:
        passed, message, _ = run_capture(
            "fuzz",
            [
                sys.executable, "tools/chaos_fuzz.py",
                *[part for seed in fuzz_seeds for part in ("--seed", str(seed))],
                "--actions", str(fuzz_actions),
                "--save-every", "100",
            ],
            300,
        )
        results.append({"label": "fuzz", "ok": passed, "message": message})
        ok = ok and passed
    if ok and args.full:
        # The release check also proves the API boundary refuses bad types without a
        # 5xx; the commit gate keeps its fixed time budget (ADR-480).
        passed, message, _ = run_capture(
            "api",
            [sys.executable, "tools/api_type_sweep.py"],
            300,
        )
        results.append({"label": "api", "ok": passed, "message": message})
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
