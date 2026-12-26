import pytest

from modules.disk_info import get_access_mode


@pytest.mark.parametrize(
    ("opts", "expected"),
    [
        ("ro", "Read-Only"),
        ("rw,errors=remount-ro", "Read/Write"),
        ("rw,relatime", "Read/Write"),
        ("ro,relatime", "Read-Only"),
    ],
)
def test_get_access_mode(opts, expected):
    assert get_access_mode(opts) == expected
