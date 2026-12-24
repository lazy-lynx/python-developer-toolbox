from types import SimpleNamespace

import psutil

from modules.memory_info import get_virtual_memory


def test_get_virtual_memory(monkeypatch):
    fake_memory_data = SimpleNamespace(
        used=1234,
        percent=10.0,
    )

    def fake_virtual_memory():
        return fake_memory_data

    monkeypatch.setattr(psutil, "virtual_memory", fake_virtual_memory)

    assert get_virtual_memory() == {
        "usage": 1234,
        "percent": 10.0,
    }
