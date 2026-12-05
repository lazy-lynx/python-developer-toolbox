import platform

import psutil


def get_processor_name():
    if platform.system() == "Linux":
        with open("/proc/cpuinfo", encoding="utf-8") as file:
            for line in file:
                if "model name" in line:
                    return line.split(":")[1].strip()

    return platform.processor()


def show_cpu_monitor():
    try:
        while True:
            cpu_percent = psutil.cpu_percent(interval=1, percpu=True)

            print("========== CPU MONITOR ==========\n")

            for index, value in enumerate(cpu_percent, start=1):
                print(f"Core {index}: {value}%")

    except KeyboardInterrupt:
        print("\nMonitoring stopped.")
