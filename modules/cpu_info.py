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


def show_cpu_monitor():
    try:
        with Live(refresh_per_second=1) as live:
            while True:
                cpu_usage = psutil.cpu_percent(interval=1, percpu=True)
                total_cpu_usage = sum(cpu_usage) / len(cpu_usage)

                table = Table(title="CPU MONITOR")

                table.add_column("Core")
                table.add_column("Usage")
                table.add_column("Load")

                table.add_row("Total", f"{total_cpu_usage:.1f}%", "Overall")

                for index, usage in enumerate(cpu_usage, start=1):
                    bar = "█" * int(usage / 10)
                    table.add_row(f"Core {index}", f"{usage}%", bar)

                live.update(table)

    except KeyboardInterrupt:
        print("\nMonitoring stopped.")
