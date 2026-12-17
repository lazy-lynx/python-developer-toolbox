import psutil

from modules.load_color import load_color


def get_ram_usage():
    ram = psutil.virtual_memory()
    return f"{ram.used / (1024**3):.2f} GiB ([{load_color(ram.percent)}]{ram.percent:.1f}%[/{load_color(ram.percent)}])"
