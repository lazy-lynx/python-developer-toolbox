import pytest

from modules.load_color import Metric, load_color


@pytest.mark.parametrize(
    ("number", "metric", "expected"),
    [
        (40, Metric.LOAD, "green"),
        (50, Metric.LOAD, "yellow"),
        (60, Metric.LOAD, "yellow"),
        (80, Metric.LOAD, "red"),
        (90, Metric.LOAD, "red"),
        (30, Metric.TEMPERATURE, "green"),
        (60, Metric.TEMPERATURE, "yellow"),
        (70, Metric.TEMPERATURE, "yellow"),
        (80, Metric.TEMPERATURE, "red"),
        (90, Metric.TEMPERATURE, "red"),
    ],
)
def test_load_color(number, metric, expected):
    assert load_color(number, metric) == expected


def test_load_color_default_metric():
    assert load_color(55) == "yellow"
