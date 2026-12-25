from types import SimpleNamespace

import psutil

from modules.disk_info import get_disk_info


def test_get_disk_info(monkeypatch):

    def fake_disk_usage(path):
        return SimpleNamespace(
            total=100000,
            used=60000,
            free=40000,
            percent=60.0,
        )

    monkeypatch.setattr(psutil, "disk_usage", fake_disk_usage)
    assert get_disk_info() == {
        "total": 100000,
        "used": 60000,
        "free": 40000,
        "percent": 60.0,
    }
