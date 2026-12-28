import platform

import psutil

from modules.cpu_info import get_processor_name
from modules.utils import GIB


def get_system_info():
    virtual_memory = psutil.virtual_memory()

    system_info = {
        "system": platform.system(),
        "machine": platform.machine(),
        "processor": get_processor_name(),
        "cpu_cores": psutil.cpu_count(logical=False),
        "cpu_threads": psutil.cpu_count(logical=True),
        "cpu_usage": psutil.cpu_percent(interval=1),
        "memory_total": virtual_memory.total,
        "memory_available": virtual_memory.available,
        "memory_percent": virtual_memory.percent,
    }
    return system_info


def show_system_info():
    print("\n=== SYSTEM INFORMATION ===")

    system_info = get_system_info()

    print(f"System: {system_info['system']}")
    print(f"Machine: {system_info['machine']}")
    print(f"Processor: {system_info['processor']}")

    print("\n=== CPU ===")
    print(f"CPU cores: {system_info['cpu_cores']}")
    print(f"CPU threads: {system_info['cpu_threads']}")
    print(f"CPU usage: {system_info['cpu_usage']}%")

    print("\n=== MEMORY ===")

    print(f"Total: {system_info['memory_total'] / GIB:.2f} GiB")
    print(f"Available: {system_info['memory_available'] / GIB:.2f} GiB")
    print(f"Usage: {system_info['memory_percent']}%")
