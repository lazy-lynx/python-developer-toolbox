import platform

import psutil
from rich.live import Live
from rich.table import Table

from modules.load_color import load_color
from modules.memory_info import get_ram_usage


def get_processor_name():
    if platform.system() == "Linux":
        with open("/proc/cpuinfo", encoding="utf-8") as file:
            for line in file:
                if "model name" in line:
                    return line.split(":")[1].strip()

    return platform.processor()


def get_temperature():
    temps = psutil.sensors_temperatures()
    sensor = temps.get("k10temp")
    if not sensor:
        return "N/A"
    return f"{sensor[0].current:.1f} °C"


def show_cpu_monitor():
    try:
        with Live(refresh_per_second=1) as live:
            while True:
                cpu_usage = psutil.cpu_percent(interval=1, percpu=True)
                total_cpu_usage = sum(cpu_usage) / len(cpu_usage)
                color = load_color(total_cpu_usage)

                table = Table(title="CPU MONITOR")

                table.add_column("Core")
                table.add_column("Usage")
                table.add_column("Load")
                table.add_column("Temperature")
                table.add_column("RAM")

                bar = "█" * round(total_cpu_usage / 10)
                table.add_row(
                    "Total",
                    f"[{color}]{total_cpu_usage:.1f}%[/{color}]",
                    f"[{color}]{bar}[/{color}]",
                    f"{get_temperature()}",
                    f"{get_ram_usage()}",
                )

                for index, usage in enumerate(cpu_usage, start=1):
                    color = load_color(usage)
                    bar = "█" * round(usage / 10)
                    table.add_row(
                        f"Core {index}",
                        f"[{color}]{usage:.1f}%[/{color}]",
                        f"[{color}]{bar}[/{color}]",
                    )

                live.update(table)

    except KeyboardInterrupt:
        print("\nMonitoring stopped.")
