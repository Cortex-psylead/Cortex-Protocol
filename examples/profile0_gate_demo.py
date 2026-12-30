"""Minimal executable demo of Cortex Protocol Profile 0 (Basic Neurorights Gate).

Demonstrates the 4 Profile 0 invariants with zero specialized hardware:
1. Closed by default (zero egress without an active session).
2. Modular, time-bounded, revocable consent (OpenCare-Consent style).
3. Zero raw biometric egress (minimum necessary response only).
4. Inspectable local audit log (plain JSONL, restricted permissions).
"""

from __future__ import annotations

import json
import math
import os
import tempfile
import threading
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Callable, Optional

MAX_TTL_SECONDS = 86_400
MAX_ID_LENGTH = 128
MAX_LOG_BYTES = 1_048_576  # 1 MiB before rotating to .1


def _validate_token(value: str, field_name: str) -> str:
    if not isinstance(value, str):
        raise ValueError(f"{field_name} must be a string")
    cleaned = value.strip()
    if not cleaned or len(cleaned) > MAX_ID_LENGTH:
        raise ValueError(f"{field_name} must be 1..{MAX_ID_LENGTH} characters")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in cleaned):
        raise ValueError(f"{field_name} must not contain control characters")
    return cleaned


def _safe_log_id(value: object) -> str:
    if not isinstance(value, str):
        return "<invalid>"
    sanitized = "".join(ch if 32 <= ord(ch) != 127 else "?" for ch in value.strip())
    return sanitized[:MAX_ID_LENGTH] or "<empty>"


@dataclass
class ConsentGrant:
    app_id: str
    purpose: str
    expires_at: float
    active: bool = True

    def is_valid(self, now: float) -> bool:
        return (
            self.active
            and isinstance(self.expires_at, (int, float))
            and not isinstance(self.expires_at, bool)
            and math.isfinite(self.expires_at)
            and math.isfinite(now)
            and now < self.expires_at
        )


class Profile0Gate:
    """Single, local, revocable gate for biological/context signals."""

    def __init__(
        self,
        log_path: Path,
        *,
        clock: Callable[[], float] = time.monotonic,
        wall_clock: Callable[[], float] = time.time,
        max_log_bytes: int = MAX_LOG_BYTES,
    ) -> None:
        self.log_path = Path(log_path)
        self._clock = clock
        self._wall_clock = wall_clock
        self._max_log_bytes = max_log_bytes
        self._lock = threading.Lock()
        self.active_grant: Optional[ConsentGrant] = None
        self.protective_pause: bool = False
        with self._lock:
            self._log_event_locked("gate_initialized", {"state": "closed"})

    def _chmod_private(self, path: Path) -> None:
        try:
            os.chmod(path, 0o600)
        except OSError:
            pass

    def _rotate_if_needed_locked(self) -> None:
        if self._max_log_bytes <= 0 or not self.log_path.exists():
            return
        try:
            if self.log_path.stat().st_size >= self._max_log_bytes:
                backup = self.log_path.with_name(self.log_path.name + ".1")
                os.replace(self.log_path, backup)
                self._chmod_private(backup)
        except OSError:
            pass

    def _log_event_locked(self, event: str, details: dict) -> None:
        # Whole-second wall timestamps limit millisecond correlation risk.
        entry = {
            "timestamp": int(self._wall_clock()),
            "event": event,
            **details,
        }
        line = (json.dumps(entry, ensure_ascii=False) + "\n").encode("utf-8")
        self.log_path.parent.mkdir(parents=True, exist_ok=True)
        self._rotate_if_needed_locked()
        fd = os.open(str(self.log_path), os.O_WRONLY | os.O_CREAT | os.O_APPEND, 0o600)
        with os.fdopen(fd, "ab") as f:
            f.write(line)
        self._chmod_private(self.log_path)

    def grant_permission(
        self, app_id: str, purpose: str, ttl_seconds: float = 300
    ) -> ConsentGrant:
        clean_app = _validate_token(app_id, "app_id")
        clean_purpose = _validate_token(purpose, "purpose")
        if (
            isinstance(ttl_seconds, bool)
            or not isinstance(ttl_seconds, (int, float))
            or not math.isfinite(ttl_seconds)
            or ttl_seconds <= 0
            or ttl_seconds > MAX_TTL_SECONDS
        ):
            raise ValueError(
                f"ttl_seconds must be a finite number in (0, {MAX_TTL_SECONDS}]"
            )

        with self._lock:
            if self.active_grant is not None:
                prev_app = self.active_grant.app_id
                self.active_grant.active = False
                self.active_grant = None
                self._log_event_locked(
                    "permission_revoked",
                    {"app_id": prev_app, "reason": "replaced_by_new_grant"},
                )

            now = self._clock()
            grant = ConsentGrant(
                app_id=clean_app,
                purpose=clean_purpose,
                expires_at=now + float(ttl_seconds),
                active=True,
            )
            self.active_grant = grant
            self._log_event_locked(
                "permission_granted",
                {
                    "app_id": clean_app,
                    "purpose": clean_purpose,
                    "ttl_seconds": ttl_seconds,
                },
            )
            return grant

    def revoke_permission(self) -> None:
        with self._lock:
            if self.active_grant is not None:
                app_id = self.active_grant.app_id
                self.active_grant.active = False
                self.active_grant = None
                self._log_event_locked("permission_revoked", {"app_id": app_id})
            else:
                self._log_event_locked("revoke_noop", {"state": "already_closed"})

    def set_protective_pause(self, enabled: bool) -> None:
        if not isinstance(enabled, bool):
            raise ValueError("enabled must be a boolean")
        with self._lock:
            self.protective_pause = enabled
            self._log_event_locked("protective_pause_changed", {"enabled": enabled})

    def get_local_status(self) -> dict:
        """Local user-facing status view (must NOT be exposed to external apps)."""
        with self._lock:
            now = self._clock()
            if self.active_grant is not None and not self.active_grant.is_valid(now):
                expired_app = self.active_grant.app_id
                self.active_grant.active = False
                self.active_grant = None
                self._log_event_locked("permission_expired", {"app_id": expired_app})
            if self.protective_pause:
                return {
                    "state": "protective_pause",
                    "has_active_grant": self.active_grant is not None,
                }
            if self.active_grant is not None:
                return {"state": "just_in_time", "app_id": self.active_grant.app_id}
            return {"state": "closed", "has_active_grant": False}

    def request_state(
        self, app_id: str, *, wants_raw_biometrics: bool = False
    ) -> dict:
        safe_app = _safe_log_id(app_id)
        opaque_denial = {"allowed": False, "state": "closed", "reason": "unavailable"}

        with self._lock:
            now = self._clock()

            # Invariant 3: Zero raw biometric egress (static policy refusal)
            if wants_raw_biometrics:
                self._log_event_locked(
                    "request_denied_raw_biometrics",
                    {"app_id": safe_app},
                )
                return {"allowed": False, "reason": "raw_biometrics_forbidden"}

            # Invariant 1 & 2: Closed by default / valid scoped consent
            if self.active_grant is None or not self.active_grant.is_valid(now):
                if self.active_grant is not None:
                    expired_app = self.active_grant.app_id
                    self.active_grant.active = False
                    self.active_grant = None
                    self._log_event_locked("permission_expired", {"app_id": expired_app})
                self._log_event_locked("request_denied_closed", {"app_id": safe_app})
                return dict(opaque_denial)

            if not isinstance(app_id, str) or self.active_grant.app_id != app_id:
                self._log_event_locked("request_denied_wrong_app", {"app_id": safe_app})
                return dict(opaque_denial)

            # Side-channel defense: keep protective_pause local-only; external
            # apps receive the exact same opaque denial as closed/unscoped.
            if self.protective_pause:
                self._log_event_locked("request_paused", {"app_id": safe_app})
                return dict(opaque_denial)

            # Minimum necessary answer (no raw waveform or persistent profile)
            self._log_event_locked("request_allowed_minimal", {"app_id": safe_app})
            return {
                "allowed": True,
                "state": "just_in_time",
                "response": "ok_for_session",
            }

    def read_audit_log(self) -> list[dict]:
        with self._lock:
            if not self.log_path.exists():
                return []
            lines = self.log_path.read_text(encoding="utf-8").splitlines()
            return [json.loads(line) for line in lines if line.strip()]


if __name__ == "__main__":
    with tempfile.TemporaryDirectory(prefix="cortex-profile0-") as tmp_dir:
        demo_log = Path(tmp_dir) / "profile0_audit.demo.jsonl"
        gate = Profile0Gate(demo_log)
        print("1. Closed by default:", gate.request_state("demo-ai-app"))
        print(
            "2. Raw biometrics denied:",
            gate.request_state("demo-ai-app", wants_raw_biometrics=True),
        )
        gate.grant_permission(
            "demo-ai-app", purpose="session_focus_check", ttl_seconds=60
        )
        print("3. Just-in-time minimal answer:", gate.request_state("demo-ai-app"))
        gate.set_protective_pause(True)
        print(
            "4a. External view during protective pause:",
            gate.request_state("demo-ai-app"),
        )
        print(
            "4b. Local user view during protective pause:",
            gate.get_local_status(),
        )
        gate.revoke_permission()
        print("5. After revocation:", gate.request_state("demo-ai-app"))
        print(
            f"\nAudit log entries written in temp dir ({demo_log}): "
            f"{len(gate.read_audit_log())}"
        )
