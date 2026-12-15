import platform

import psutil
from rich.live import Live
from rich.table import Table


def get_processor_name():
    if platform.system() == "Linux":
        with open("/proc/cpuinfo", encoding="utf-8") as file:
            for line in file:
                if "model name" in line:
                    return line.split(":")[1].strip()

    return platform.processor()


def load_color(usage: float) -> str:
    if usage < 50:
        return "green"
    if usage < 80:
        return "yellow"
    return "red"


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

                bar = "█" * round(total_cpu_usage / 10)
                table.add_row(
                    "Total",
                    f"[{color}]{total_cpu_usage:.1f}%[/{color}]",
                    f"[{color}]{bar}[/{color}]",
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
