def load_color(usage: float) -> str:
    if usage < 50:
        return "green"
    if usage < 80:
        return "yellow"
    return "red"
