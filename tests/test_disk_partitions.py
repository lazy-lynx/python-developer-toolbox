from types import SimpleNamespace

import psutil

from modules.disk_info import get_disk_partitions, get_partition_usage


def test_get_disk_partitions_skips_loop_devices(monkeypatch):
    fake_partitions = [
        SimpleNamespace(
            device="/dev/sda1",
            mountpoint="/",
            fstype="ext4",
            opts="rw,relatime",
        ),
        SimpleNamespace(
            device="/dev/loop0",
            mountpoint="/snap/core",
            fstype="squashfs",
            opts="ro,nodev",
        ),
    ]

    def fake_disk_partitions():
        return fake_partitions

    monkeypatch.setattr(psutil, "disk_partitions", fake_disk_partitions)

    assert get_disk_partitions() == [
        {
            "device": "/dev/sda1",
            "mountpoint": "/",
            "fstype": "ext4",
            "opts": "rw,relatime",
            "access_mode": "Read/Write",
        }
    ]


def test_get_partition_usage(monkeypatch):
    def fake_disk_usage(path):
        return SimpleNamespace(
            total=1000,
            used=600,
            free=400,
            percent=60.0,
        )

    monkeypatch.setattr(psutil, "disk_usage", fake_disk_usage)

    assert get_partition_usage("/") == {
        "total": 1000,
        "used": 600,
        "free": 400,
        "percent": 60.0,
    }


def test_get_partition_usage_returns_none_on_error(monkeypatch):
    def fake_disk_usage(path):
        raise PermissionError("Access denied")

    monkeypatch.setattr(psutil, "disk_usage", fake_disk_usage)

    assert get_partition_usage("/") is None
