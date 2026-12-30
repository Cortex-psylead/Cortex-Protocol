import os
from pathlib import Path
import pytest
from examples.profile0_gate_demo import MAX_TTL_SECONDS, Profile0Gate


class FakeClock:
    def __init__(self, start: float = 100.0) -> None:
        self.now = start
    def __call__(self) -> float:
        return self.now
    def advance(self, seconds: float) -> None:
        self.now += seconds


def test_profile0_invariants(tmp_path: Path) -> None:
    log_file = tmp_path / "audit.jsonl"
    gate = Profile0Gate(log_file)
    res = gate.request_state("app-a")
    assert res["allowed"] is False and res["state"] == "closed"
    gate.grant_permission("app-a", purpose="focus_hint", ttl_seconds=60)
    raw = gate.request_state("app-a", wants_raw_biometrics=True)
    assert raw["allowed"] is False and raw["reason"] == "raw_biometrics_forbidden"
    ok = gate.request_state("app-a")
    assert ok["allowed"] is True and ok["state"] == "just_in_time"
    assert gate.request_state("app-b") == res
    gate.set_protective_pause(True)
    paused = gate.request_state("app-a")
    assert paused == res and "protective_pause" not in str(paused)
    assert gate.get_local_status()["state"] == "protective_pause"
    gate.revoke_permission()
    assert gate.request_state("app-a") == res
    entries = gate.read_audit_log()
    events = [e["event"] for e in entries]
    for name in ("gate_initialized", "permission_granted", "request_denied_raw_biometrics", "request_paused", "permission_revoked"):
        assert name in events
    assert all(isinstance(e["timestamp"], int) for e in entries)
    if os.name == "posix":
        assert (log_file.stat().st_mode & 0o777) == 0o600


def test_ttl_expiration_and_non_finite(tmp_path: Path) -> None:
    mono = FakeClock(500.0)
    gate = Profile0Gate(tmp_path / "audit.jsonl", clock=mono, wall_clock=lambda: 1700000000.9)
    grant = gate.grant_permission("app-a", purpose="focus_hint", ttl_seconds=30)
    mono.advance(29.0)
    assert gate.request_state("app-a")["allowed"] is True
    mono.advance(1.0)
    assert gate.request_state("app-a") == {"allowed": False, "state": "closed", "reason": "unavailable"}
    assert gate.get_local_status()["state"] == "closed"
    assert grant.active is False and "permission_expired" in [e["event"] for e in gate.read_audit_log()]
    grant2 = gate.grant_permission("app-a", purpose="focus_hint", ttl_seconds=60)
    grant2.expires_at = float("nan")
    assert gate.request_state("app-a")["allowed"] is False


def test_invalid_inputs_and_sanitization(tmp_path: Path) -> None:
    gate = Profile0Gate(tmp_path / "audit.jsonl")
    for bad in (0, -10, True, False, float("inf"), float("nan"), MAX_TTL_SECONDS + 1):
        with pytest.raises(ValueError):
            gate.grant_permission("app-a", purpose="focus", ttl_seconds=bad)
    for bad_s in ("", "   ", "a\nb", "a\rb", "a" * 200):
        with pytest.raises(ValueError):
            gate.grant_permission(bad_s, purpose="focus", ttl_seconds=60)
        with pytest.raises(ValueError):
            gate.grant_permission("app-a", purpose=bad_s, ttl_seconds=60)
    with pytest.raises(ValueError):
        gate.set_protective_pause(1)  # type: ignore[arg-type]
    assert gate.request_state("bad\napp\x00id") == {"allowed": False, "state": "closed", "reason": "unavailable"}
    assert "\n" not in gate.read_audit_log()[-1]["app_id"]


def test_overwrite_pause_opacity_and_rotation(tmp_path: Path) -> None:
    gate = Profile0Gate(tmp_path / "audit.jsonl")
    closed = gate.request_state("app-a")
    gate.grant_permission("app-a", purpose="focus", ttl_seconds=60)
    wrong = gate.request_state("app-b")
    gate.grant_permission("app-b", purpose="focus", ttl_seconds=60)
    assert gate.request_state("app-a")["allowed"] is False
    rev = [e for e in gate.read_audit_log() if e["event"] == "permission_revoked"]
    assert len(rev) == 1 and rev[0]["reason"] == "replaced_by_new_grant"
    gate.set_protective_pause(True)
    assert closed == wrong == gate.request_state("app-b") == gate.request_state("app-a")
    rot = Profile0Gate(tmp_path / "rot.jsonl", max_log_bytes=200)
    for _ in range(10):
        rot.request_state("app-a")
    assert (tmp_path / "rot.jsonl.1").exists()
