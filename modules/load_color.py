from enum import Enum


class Metric(Enum):
    LOAD = (50, 80)
    TEMPERATURE = (60, 80)


def load_color(value: float, metric: Metric = Metric.LOAD) -> str:
    warn, crit = metric.value
    if value < warn:
        return "green"
    if value < crit:
        return "yellow"
    return "red"
