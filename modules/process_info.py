import time

import psutil


def show_processes():
    print("\n=== RUNNING PROCESSES ===")

    processes = []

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

            print(f"PID: {process.pid}")
            print(f"Name: {process.name()}")
            print(f"Status: {process.status()}")
            print(f"CPU: {cpu_percent}%")
            print(f"Memory: {process.memory_info()}")
            print("-" * 30)

        except psutil.Error:
            continue
