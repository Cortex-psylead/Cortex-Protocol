"""Minimal executable demo of Cortex Protocol Profile 0 (Basic Neurorights Gate).

Demonstrates the 4 Profile 0 invariants with zero specialized hardware:
1. Closed by default (zero egress without an active session).
2. Modular, time-bounded, revocable consent (OpenCare-Consent style).
3. Zero raw biometric egress (minimum necessary response only).
4. Inspectable local audit log (plain JSONL).
"""

from __future__ import annotations

import json
import time
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import Optional


@dataclass
class ConsentGrant:
    app_id: str
    purpose: str
    expires_at: float
    active: bool = True

    def is_valid(self, now: float) -> bool:
        return self.active and now < self.expires_at


class Profile0Gate:
    """Single, local, revocable gate for biological/context signals."""

    def __init__(self, log_path: Path) -> None:
        self.log_path = log_path
        self.active_grant: Optional[ConsentGrant] = None
        self.protective_pause: bool = False
        self._log_event("gate_initialized", {"state": "closed"})

    def _log_event(self, event: str, details: dict) -> None:
        entry = {
            "timestamp": round(time.time(), 3),
            "event": event,
            **details,
        }
        self.log_path.parent.mkdir(parents=True, exist_ok=True)
        with self.log_path.open("a", encoding="utf-8") as f:
            f.write(json.dumps(entry, ensure_ascii=False) + "\n")

    def grant_permission(self, app_id: str, purpose: str, ttl_seconds: int = 300) -> ConsentGrant:
        grant = ConsentGrant(
            app_id=app_id,
            purpose=purpose,
            expires_at=time.time() + ttl_seconds,
            active=True,
        )
        self.active_grant = grant
        self._log_event(
            "permission_granted",
            {"app_id": app_id, "purpose": purpose, "ttl_seconds": ttl_seconds},
        )
        return grant

    def revoke_permission(self) -> None:
        if self.active_grant is not None:
            app_id = self.active_grant.app_id
            self.active_grant.active = False
            self.active_grant = None
            self._log_event("permission_revoked", {"app_id": app_id})
        else:
            self._log_event("revoke_noop", {"state": "already_closed"})

    def set_protective_pause(self, enabled: bool) -> None:
        self.protective_pause = enabled
        self._log_event("protective_pause_changed", {"enabled": enabled})

    def request_state(self, app_id: str, *, wants_raw_biometrics: bool = False) -> dict:
        now = time.time()

        # Invariant 3: Zero raw biometric egress
        if wants_raw_biometrics:
            self._log_event(
                "request_denied_raw_biometrics",
                {"app_id": app_id},
            )
            return {"allowed": False, "reason": "raw_biometrics_forbidden"}

        # Invariant 1 & 2: Closed by default / valid scoped consent
        if self.active_grant is None or not self.active_grant.is_valid(now):
            self._log_event("request_denied_closed", {"app_id": app_id})
            return {"allowed": False, "state": "closed", "reason": "no_active_consent"}

        if self.active_grant.app_id != app_id:
            self._log_event("request_denied_wrong_app", {"app_id": app_id})
            return {"allowed": False, "reason": "consent_scope_mismatch"}

        # Human-facing state: Protective Pause adds friction instead of silent profiling
        if self.protective_pause:
            self._log_event("request_paused", {"app_id": app_id})
            return {
                "allowed": False,
                "state": "protective_pause",
                "reason": "overload_friction_active",
            }

        # Minimum necessary answer (no raw waveform or persistent profile)
        self._log_event("request_allowed_minimal", {"app_id": app_id})
        return {
            "allowed": True,
            "state": "just_in_time",
            "response": "ok_for_session",
        }

    def read_audit_log(self) -> list[dict]:
        if not self.log_path.exists():
            return []
        lines = self.log_path.read_text(encoding="utf-8").splitlines()
        return [json.loads(line) for line in lines if line.strip()]


if __name__ == "__main__":
    demo_log = Path("examples/profile0_audit.demo.jsonl")
    if demo_log.exists():
        demo_log.unlink()

    gate = Profile0Gate(demo_log)
    print("1. Closed by default:", gate.request_state("demo-ai-app"))
    print("2. Raw biometrics denied:", gate.request_state("demo-ai-app", wants_raw_biometrics=True))
    gate.grant_permission("demo-ai-app", purpose="session_focus_check", ttl_seconds=60)
    print("3. Just-in-time minimal answer:", gate.request_state("demo-ai-app"))
    gate.set_protective_pause(True)
    print("4. Protective pause:", gate.request_state("demo-ai-app"))
    gate.revoke_permission()
    print("5. After revocation:", gate.request_state("demo-ai-app"))
    print(f"\nAudit log entries written to {demo_log}: {len(gate.read_audit_log())}")
