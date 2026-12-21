import time

import psutil

from modules.utils import MIB


def show_processes():
    print("\n=== RUNNING PROCESSES ===")

    processes: list[psutil.Process] = []

    for process in psutil.process_iter():
        try:
            process.cpu_percent()
            processes.append(process)
        except psutil.Error:
            continue

    time.sleep(1)

    for process in processes:
        try:
            cpu_percent = process.cpu_percent()
            memory_mib = process.memory_info().rss / MIB

            print(f"PID: {process.pid}")
            print(f"Name: {process.name()}")
            print(f"Status: {process.status()}")
            print(f"CPU: {cpu_percent}%")
            print(f"Memory: {memory_mib:.2f} MiB")
            print("-" * 30)

        except psutil.Error:
            continue
