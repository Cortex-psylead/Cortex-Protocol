from pathlib import Path
from examples.profile0_gate_demo import Profile0Gate


def test_profile0_invariants(tmp_path: Path) -> None:
    log_file = tmp_path / "audit.jsonl"
    gate = Profile0Gate(log_file)

    # 1. Closed by default
    res = gate.request_state("app-a")
    assert res["allowed"] is False
    assert res["state"] == "closed"

    # 2. Zero raw biometric egress even with active consent
    gate.grant_permission("app-a", purpose="focus_hint", ttl_seconds=60)
    raw_res = gate.request_state("app-a", wants_raw_biometrics=True)
    assert raw_res["allowed"] is False
    assert raw_res["reason"] == "raw_biometrics_forbidden"

    # 3. Minimal response allowed for authorized app, denied for others
    ok_res = gate.request_state("app-a")
    assert ok_res["allowed"] is True
    assert ok_res["state"] == "just_in_time"
    assert gate.request_state("app-b")["allowed"] is False

    # 4. Protective pause adds friction
    gate.set_protective_pause(True)
    paused = gate.request_state("app-a")
    assert paused["allowed"] is False
    assert paused["state"] == "protective_pause"

    # 5. Revocation closes the gate immediately
    gate.revoke_permission()
    assert gate.request_state("app-a")["allowed"] is False

    # 6. Inspectable local audit log
    events = [entry["event"] for entry in gate.read_audit_log()]
    assert "gate_initialized" in events
    assert "permission_granted" in events
    assert "request_denied_raw_biometrics" in events
    assert "permission_revoked" in events
