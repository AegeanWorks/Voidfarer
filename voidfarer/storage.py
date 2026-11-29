"""Crash-resilient storage engine and atomic persistence for VoidFarer."""

from __future__ import annotations

import json
import os
import re
import shutil
import threading
import time
import uuid
from pathlib import Path
from typing import Any, Callable

from voidfarer.models import GameState

_SLOT_NAME_RE = re.compile(r"^[A-Za-z0-9_-]{1,40}$")


CHECKPOINT_SLOT = "checkpoint"


class StorageManager:
    """Manages power-loss safe atomic persistence and shadow backups."""

    def __init__(self, data_dir: Path | str) -> None:
        self.data_dir = Path(data_dir)
        self.data_dir.mkdir(parents=True, exist_ok=True)
        self.save_file = self.data_dir / "voidfarer_save.json"
        self._write_lock = threading.Lock()
        # The slot the player is currently in: an unslotted save (autosave, ticker,
        # checkpoint-free flows) follows it instead of always clobbering "default" (ADR-413).
        self.active_slot = "default"
        # Caller-visible outcome of the last load (ADR-470): which source served the
        # state, whether the primary was corrupt, and where the quarantine went.
        self.last_load_report: dict[str, Any] = {
            "slot": "", "source": "primary", "recovered": False, "quarantine": None,
        }

    def _write_atomic(self, target_path: Path, data: dict[str, Any]) -> Path:
        """Write JSON payload atomically using a unique temporary file, fsync, and shadow backup."""
        with self._write_lock:
            # Check free disk space (> 10MB)
            if hasattr(shutil, "disk_usage"):
                stat = shutil.disk_usage(self.data_dir)
                if stat.free < 10 * 1024 * 1024:
                    raise OSError("Insufficient disk space (< 10MB free)")

            token = uuid.uuid4().hex
            temp_path = self.data_dir / f".tmp_{target_path.name}_{token}"
            backup_path = target_path.with_suffix(".bak")

            payload = json.dumps(data, indent=2)
            with open(temp_path, "w", encoding="utf-8") as f:
                f.write(payload)
                f.flush()
                os.fsync(f.fileno())

            if target_path.exists():
                # Keep the last known good save as the backup by renaming it instead of
                # copying it: a rename is metadata-only, while copying the 470 KB save
                # and fsyncing the copy cost more than writing the new save itself (ADR-419).
                # If the process dies before the install below, the primary is missing and
                # load() falls back to this backup, which is the previous state.
                backup_temp = self.data_dir / f".tmp_{backup_path.name}_{token}"
                try:
                    try:
                        os.replace(target_path, backup_path)
                    except OSError:
                        shutil.copy2(target_path, backup_temp)
                        with open(backup_temp, "rb+") as bf:
                            os.fsync(bf.fileno())
                        os.replace(backup_temp, backup_path)
                except OSError:
                    backup_temp.unlink(missing_ok=True)

            last_error: OSError | None = None
            for _ in range(5):
                try:
                    os.replace(temp_path, target_path)
                    break
                except OSError as exc:
                    last_error = exc
                    time.sleep(0.02)
            else:
                temp_path.unlink(missing_ok=True)
                raise OSError(f"Atomic save failed for {target_path}") from last_error

            return target_path

    def _read_json_file(self, target_path: Path) -> dict[str, Any] | None:
        try:
            with open(target_path, "r", encoding="utf-8") as f:
                data = json.load(f)
            return data if isinstance(data, dict) else None
        except (json.JSONDecodeError, OSError, UnicodeDecodeError):
            return None

    def _unique_corrupt_path(self, target_path: Path) -> Path:
        """A collision-proof quarantine name; two loads in one second must not merge."""
        return self.data_dir / (
            f"{target_path.name}.corrupt_{int(time.time())}_{uuid.uuid4().hex[:8]}"
        )

    def _quarantine(self, target_path: Path) -> str | None:
        if not target_path.exists():
            return None
        corrupt_path = self._unique_corrupt_path(target_path)
        try:
            os.replace(target_path, corrupt_path)
        except OSError:
            # Never delete the only evidence of a corrupt save. A failed rename
            # leaves the source in place so CLI/REST can still report CORRUPT.
            return None
        return corrupt_path.name

    def _slot_path(self, slot: str | None = None) -> tuple[str, Path]:
        normalized = resolve_slot_name(slot)
        if normalized == "default":
            return "default", self.save_file
        return normalized, self.data_dir / f"voidfarer_save_{normalized}.json"

    def save(
        self, state: GameState, slot: str | None = None, *, activate: bool = True
    ) -> Path:
        """Atomically persist state into the requested or active save slot.

        An unslotted save follows ``active_slot`` so loading a named campaign and then
        autosaving never overwrites a different branch. The checkpoint writer opts out
        with ``activate=False`` so the safety net cannot become the active slot (ADR-413).
        """
        normalized = resolve_slot_name(slot) if slot is not None else self.active_slot
        _, target_path = self._slot_path(normalized)
        if activate:
            self.active_slot = normalized
        return self._write_atomic(target_path, state.to_dict())

    def checkpoint_writer(self) -> Callable[[GameState], None]:
        """A hook that rolls the 'checkpoint' slot, for an engine to call before a risky move."""
        return lambda state: self.save(state, CHECKPOINT_SLOT, activate=False)

    def load(self, slot: str | None = None) -> GameState | None:
        """Load the requested or active slot, quarantining corrupt data and recording a report.

        The report in ``last_load_report`` tells the caller whether the primary served
        the state, whether a corrupt primary was quarantined, and whether the backup
        was used (ADR-470). It stores no save-schema data and does not change the
        returned state.
        """
        normalized = resolve_slot_name(slot) if slot is not None else self.active_slot
        report: dict[str, Any] = {
            "slot": normalized, "source": "primary", "recovered": False, "quarantine": None,
        }
        _, primary = self._slot_path(normalized)
        data = self._read_json_file(primary)
        if data is None:
            if primary.exists():
                report["quarantine"] = self._quarantine(primary)
        else:
            try:
                state = GameState.from_dict(data)
            except (KeyError, TypeError, ValueError, AttributeError):
                report["quarantine"] = self._quarantine(primary)
            else:
                self.active_slot = normalized
                self.last_load_report = report
                return state

        backup_data = self._read_json_file(primary.with_suffix(".bak"))
        if backup_data is None:
            report["source"] = "none"
            self.last_load_report = report
            return None
        try:
            state = GameState.from_dict(backup_data)
        except (KeyError, TypeError, ValueError, AttributeError):
            report["source"] = "none"
            self.last_load_report = report
            return None
        self.active_slot = normalized
        report["source"] = "backup"
        report["recovered"] = True
        self.last_load_report = report
        return state

    def clear(self, slot: str | None = None) -> bool:
        """Remove save file and shadow backup for the given or active slot."""
        normalized = resolve_slot_name(slot) if slot is not None else self.active_slot
        _, target_path = self._slot_path(normalized)
        backup_path = target_path.with_suffix(".bak")
        existed = target_path.exists() or backup_path.exists()
        target_path.unlink(missing_ok=True)
        backup_path.unlink(missing_ok=True)
        if normalized == self.active_slot:
            self.active_slot = "default"
        return existed

    def delete_save(self, slot: str | None = None) -> bool:
        """Delete a save slot and its shadow backup."""
        return self.clear(slot=slot)

    def list_saves(self) -> list[dict[str, Any]]:
        """List all available save slots with summary metadata."""
        candidates: list[tuple[str, Path]] = []
        if self.save_file.exists() or self.save_file.with_suffix(".bak").exists():
            candidates.append(("default", self.save_file))

        for path in sorted(self.data_dir.glob("voidfarer_save_*.json")):
            stem_suffix = path.stem[len("voidfarer_save_"):]
            if _SLOT_NAME_RE.match(stem_suffix) and stem_suffix != "default":
                candidates.append((stem_suffix, path))

        known = {slot for slot, _ in candidates}
        for path in sorted(self.data_dir.glob("voidfarer_save_*.bak")):
            stem_suffix = path.stem[len("voidfarer_save_"):]
            if (
                _SLOT_NAME_RE.match(stem_suffix)
                and stem_suffix != "default"
                and stem_suffix not in known
            ):
                candidates.append((stem_suffix, path.with_suffix(".json")))
                known.add(stem_suffix)

        summaries: list[dict[str, Any]] = []
        for slot_name, path in candidates:
            data = self._read_json_file(path)
            health = "ok"
            if not isinstance(data, dict):
                data = self._read_json_file(path.with_suffix(".bak"))
                health = "backup" if isinstance(data, dict) else "corrupt"
            if not isinstance(data, dict):
                # Keep an unreadable slot visible so a player can overwrite or delete it
                # instead of seeing it vanish (ADR-481).
                data = {}
            summaries.append(_extract_save_summary(slot_name, path, data, health))
        return summaries


RESERVED_SLOT_NAMES = {"default": "default", CHECKPOINT_SLOT.casefold(): CHECKPOINT_SLOT}


def resolve_slot_name(slot: str | None = None) -> str:
    """Validate and normalize a save slot identifier.

    Windows paths are case-insensitive, so a case variant of a reserved slot
    would otherwise alias the real file and let a player overwrite the
    pre-jump safety net (ADR-301/413).
    """
    if slot is None:
        return "default"
    if not isinstance(slot, str):
        raise ValueError("Save slot must be a string.")
    cleaned = slot.strip()
    reserved = RESERVED_SLOT_NAMES.get(cleaned.casefold())
    if reserved is not None:
        return reserved
    if cleaned == "":
        return "default"
    if not _SLOT_NAME_RE.match(cleaned):
        raise ValueError(
            f"Invalid save slot '{slot}'. Why: slot names must be 1-40 ASCII letters, digits, '_' or '-'. "
            "Fix: choose a safe slot name such as 'slot_1' or 'alpha'."
        )
    return cleaned


def _safe_int(value: Any, default: int = 0) -> int:
    """Coerce a save field to int without letting one malformed slot hide every slot."""
    try:
        return int(value)
    except (TypeError, ValueError):
        return default


def _extract_save_summary(
    slot_name: str, path: Path, data: dict[str, Any], health: str = "ok"
) -> dict[str, Any]:
    """Build a compact metadata dictionary for a save slot.

    ``health`` is ``ok`` for a readable primary, ``backup`` when only the shadow copy
    served the summary, and ``corrupt`` when neither copy parsed (ADR-481).
    """
    ship = data.get("ship") if isinstance(data.get("ship"), dict) else {}
    time_data = data.get("time") if isinstance(data.get("time"), dict) else {}
    ticks = _safe_int(time_data.get("tick", time_data.get("ticks", 0)) or 0)
    date_str = str(time_data.get("date") or "01.01.3042")
    stat_path = path if path.exists() else path.with_suffix(".bak")
    try:
        mtime = int(stat_path.stat().st_mtime)
    except OSError:
        mtime = 0
    return {
        "slot": slot_name,
        "health": health,
        "filename": path.name,
        "commander_name": str(ship.get("commander_name", "Astraea")),
        "callsign": str(ship.get("callsign", "VF-01")),
        "ship_class": str(ship.get("ship_class", "Vanguard Scout")),
        "current_system_id": str(ship.get("current_system_id", "sol")),
        "credits": _safe_int(ship.get("credits", 0) or 0),
        "tick": ticks,
        "stardate": date_str,
        "updated_at": mtime,
    }
