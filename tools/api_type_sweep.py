"""Adversarial type sweep: every POST action must refuse bad types without a 5xx.

The engine guards quantities, coordinates and ids on each entry point, but a guard added
later can leave one route raising an unexpected type error, which the server reports as a
500. This tool enumerates ``GET /api/agent/actions``, fills each route's declared fields
with adversarial values (strings, booleans, floats, huge and negative integers, nulls) and
fails if any request answers 5xx.
"""

from __future__ import annotations

import argparse
import json
import sys
import tempfile
import threading
from pathlib import Path
from typing import Any, Optional, Sequence

PROJECT_DIR = Path(__file__).resolve().parent.parent
if str(PROJECT_DIR) not in sys.path:
    sys.path.insert(0, str(PROJECT_DIR))

from voidfarer.agent_play import ApiClient  # noqa: E402
from voidfarer.engine import SimulationEngine  # noqa: E402
from voidfarer.server import ThreadedHTTPServer, VoidFarerHandler  # noqa: E402
from voidfarer.storage import StorageManager  # noqa: E402

# Each value replaces every declared field of a route, one mode at a time.
ADVERSARIAL_VALUES: dict[str, Any] = {
    "string": "x",
    "bool": True,
    "float": 1.5,
    "huge": 10 ** 18,
    "negative": -999,
    "null": None,
}


def adversarial_payloads(fields: Sequence[str]) -> list[tuple[str, dict[str, Any]]]:
    """One payload per adversarial mode, filling every declared field."""
    return [(name, {field: value for field in fields}) for name, value in ADVERSARIAL_VALUES.items()]


def sweep(port: int) -> dict:
    """Send every adversarial payload to every advertised route; collect 5xx answers."""
    client = ApiClient(port=port)
    status, payload = client.get("/api/agent/actions")
    if status != 200:
        detail = str(payload.get("message") or "no action catalog")
        return {"ok": False, "routes": 0, "requests": 0, "errors": [],
                "message": f"GET /api/agent/actions -> {status}: {detail}"}
    routes = payload.get("actions") or []
    errors = []
    requests = 0
    for entry in routes:
        path = str(entry.get("path") or "")
        fields = [str(name) for name in entry.get("fields") or []]
        if not path or not fields:
            continue
        for label, body in adversarial_payloads(fields):
            requests += 1
            status_code, response = client.post(path, body)
            if status_code == 0 or status_code >= 500:
                errors.append({
                    "path": path,
                    "mode": label,
                    "status": status_code,
                    "message": str(response.get("message") or "")[:160],
                })
    return {"ok": not errors, "routes": len(routes), "requests": requests, "errors": errors}


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description=(
            "Send adversarial payloads to every POST action and fail on a 5xx answer."
        ),
    )
    parser.add_argument("--json", action="store_true", help="Print the raw report as JSON")
    args = parser.parse_args(argv)

    with tempfile.TemporaryDirectory() as temp_dir:
        engine = SimulationEngine(seed=42)
        engine.allow_decision_events = True
        engine.orbit("sol_body_1")
        engine.state = engine._clone_state(ship=engine._clone_ship(credits=5000))
        VoidFarerHandler.engine = engine
        VoidFarerHandler.storage = StorageManager(temp_dir)
        VoidFarerHandler.static_dir = PROJECT_DIR / "voidfarer" / "static"
        server = ThreadedHTTPServer(("127.0.0.1", 0), VoidFarerHandler)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            report = sweep(server.server_port)
        finally:
            server.shutdown()
            server.server_close()
            thread.join(timeout=2.0)

    if args.json:
        print(json.dumps(report, indent=2))
        return 0 if report["ok"] else 1
    if not report["ok"] and report.get("message"):
        print(f"FAIL api sweep: {report['message']}")
        return 1
    print(
        f"api sweep: {report['requests']} adversarial requests across "
        f"{report['routes']} routes, {len(report['errors'])} server errors"
    )
    for error in report["errors"][:10]:
        print(f"  5xx {error['path']} [{error['mode']}] -> {error['status']}: {error['message']}")
    if report["errors"]:
        print("Why: a route raised an unexpected error instead of refusing the payload.")
        print("Fix: guard the field in the engine entry point and add a failing test.")
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
