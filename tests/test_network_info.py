from types import SimpleNamespace

import psutil

from modules.network_info import get_network_info


def test_get_network_info(monkeypatch):
    fake_network_data = SimpleNamespace(
        bytes_sent=100,
        bytes_recv=50,
        packets_sent=250,
        packets_recv=400,
    )

    def fake_net_io_counters():
        return fake_network_data

    monkeypatch.setattr(psutil, "net_io_counters", fake_net_io_counters)

    assert get_network_info() == {
        "bytes_sent": 100,
        "bytes_recv": 50,
        "packets_sent": 250,
        "packets_recv": 400,
    }
