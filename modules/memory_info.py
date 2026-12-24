import psutil

from modules.load_color import load_color
from modules.utils import GIB


def get_virtual_memory():
    ram = psutil.virtual_memory()

    return {
        "usage": ram.used,
        "percent": ram.percent,
    }


def get_ram_usage():
    ram = get_virtual_memory()
    usage = ram["usage"] / GIB
    percent = ram["percent"]
    color = load_color(percent)

    return f"{usage:.2f} GiB ([{color}]{percent:.1f}%[/{color}])"
