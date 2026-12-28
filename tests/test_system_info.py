import platform
from types import SimpleNamespace

import psutil

from modules import system_info


def test_get_system_info(monkeypatch):
    def fake_cpu_count(logical):
        if logical:
            return 24
        else:
            return 7

    def fake_cpu_percent(interval):
        return 45.0

    def fake_virtual_memory():
        return SimpleNamespace(
            total=10000,
            available=40000,
            percent=40.0,
        )

    monkeypatch.setattr(platform, "system", lambda: "Linux")
    monkeypatch.setattr(platform, "machine", lambda: "compX")
    monkeypatch.setattr(psutil, "virtual_memory", fake_virtual_memory)
    monkeypatch.setattr(psutil, "cpu_count", fake_cpu_count)
    monkeypatch.setattr(psutil, "cpu_percent", fake_cpu_percent)
    monkeypatch.setattr(system_info, "get_processor_name", lambda: "ULTRA")

    assert system_info.get_system_info() == {
        "system": "Linux",
        "machine": "compX",
        "processor": "ULTRA",
        "cpu_cores": 7,
        "cpu_threads": 24,
        "cpu_usage": 45.0,
        "memory_total": 10000,
        "memory_available": 40000,
        "memory_percent": 40.0,
    }
