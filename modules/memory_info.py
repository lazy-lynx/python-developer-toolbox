import psutil

from modules.load_color import load_color
from modules.utils import GIB


def get_ram_usage():
    ram = psutil.virtual_memory()
    usage = ram.used / GIB
    percent = ram.percent

    color = load_color(ram.percent)

    return f"{usage:.2f} GiB ([{color}]{percent:.1f}%[/{color}])"
