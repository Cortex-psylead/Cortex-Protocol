import secrets
import numpy as np
import pytest
from src.sal.cognitive_shield_v2 import AnonymousTensorFactory


def test_obfuscate_v2_finite_no_zero_leak_and_arbitrary_length() -> None:
    salt = secrets.token_bytes(32)
    zeros = np.zeros(5, dtype=np.float64)
    out = AnonymousTensorFactory.obfuscate(zeros, salt, "sensor-01")
    assert out.shape == (5,) and out.dtype == np.float64
    assert np.all(np.isfinite(out)) and np.all((out >= 0.0) & (out < 1.0))
    assert not np.all(out == 0.0)

    long_out = AnonymousTensorFactory.obfuscate(
        np.linspace(0.0, 1.0, 16, dtype=np.float64), salt, "sensor-01"
    )
    assert long_out.shape == (16,) and np.all(np.isfinite(long_out))


def test_obfuscate_v2_deterministic_and_salt_sensitive() -> None:
    features = np.array([0.2, 0.1, 0.15, 0.3, 0.5], dtype=np.float64)
    s1, s2 = secrets.token_bytes(32), secrets.token_bytes(32)
    a1 = AnonymousTensorFactory.obfuscate(features, s1, "sensor-01")
    assert np.array_equal(a1, AnonymousTensorFactory.obfuscate(features, s1, "sensor-01"))
    assert not np.allclose(a1, AnonymousTensorFactory.obfuscate(features, s2, "sensor-01"))


def test_obfuscate_v2_rejects_bad_inputs() -> None:
    salt = secrets.token_bytes(32)
    with pytest.raises(ValueError):
        AnonymousTensorFactory.obfuscate(np.array([np.nan, 0.1]), salt, "sensor-01")
    with pytest.raises(ValueError):
        AnonymousTensorFactory.obfuscate(np.array([0.1, 0.2]), b"", "sensor-01")
