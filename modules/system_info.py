import platform

import psutil

from modules.cpu_info import get_processor_name
from modules.utils import GIB


def show_system_info():
    print("\n=== SYSTEM INFORMATION ===")

    print(f"System: {platform.system()}")
    print(f"Machine: {platform.machine()}")
    print(f"Processor: {get_processor_name()}")

    print("\n=== CPU ===")
    print(f"CPU cores: {psutil.cpu_count(logical=False)}")
    print(f"CPU threads: {psutil.cpu_count(logical=True)}")
    print(f"CPU usage: {psutil.cpu_percent(interval=1)}%")

    print("\n=== MEMORY ===")

    memory = psutil.virtual_memory()

    print(f"Total: {memory.total / GIB:.2f} GiB")
    print(f"Available: {memory.available / GIB:.2f} GiB")
    print(f"Usage: {memory.percent}%")
