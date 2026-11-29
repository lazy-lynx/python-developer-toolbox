import platform
import time

import psutil

GIB = 1024**3


def get_processor_name():
    if platform.system() == "Linux":
        with open("/proc/cpuinfo", encoding="utf-8") as file:
            for line in file:
                if "model name" in line:
                    return line.split(":")[1].strip()

    return platform.processor()


def show_disk_info():
    disk = psutil.disk_usage("/")

    disk_total = disk.total / GIB
    disk_used = disk.used / GIB
    disk_free = disk.free / GIB

    print("\n=== DISK INFORMATION ===")
    print(f"Total: {disk_total:.2f} GiB")
    print(f"Used: {disk_used:.2f} GiB")
    print(f"Free: {disk_free:.2f} GiB")
    print(f"Usage: {disk.percent}%")


def show_disk_partitions():
    print("\n=== DISK PARTITIONS ===")
    partitions = psutil.disk_partitions()

    for partition in partitions:
        partion_device = partition.device

        if partion_device.startswith("/dev/loop"):
            continue

        print(f"Device: {partition.device}")
        print(f"Mountpoint: {partition.mountpoint}")
        print(f"File system type: {partition.fstype}")

        try:
            partition_usage = psutil.disk_usage(partition.mountpoint)
            print(f"Total Size: {partition_usage.total / GIB:.2f} GiB")
            print(f"Used: {partition_usage.used / GIB:.2f} GiB")
            print(f"Free: {partition_usage.free / GIB:.2f} GiB")
            print(f"Usage: {partition_usage.percent}%")
        except OSError as error:
            print(f"Unable to access partition: {error}")

        print("-" * 30)


def show_processes():
    print("\n=== RUNNING PROCESSES ===")

    processes = []

    for process in psutil.process_iter():
        cpu_percent = process.cpu_percent()

        try:
            process.cpu_percent()
            processes.append(process)
        except psutil.Error:
            continue

        time.sleep(1)

        for process in processes:
            try:
                cpu_percent = process.cpu_percent()

                # if cpu_percent == 0.0:
                #     continue

                print(f"PID: {process.pid}")
                print(f"Name: {process.name()}")
                print(f"Status: {process.status()}")
                print(f"CPU: {cpu_percent}%")
                print(f"Memory: {process.memory_info()}")
                print("-" * 30)

            except psutil.Error:
                continue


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


if __name__ == "__main__":
    # show_system_info()
    # show_disk_info()
    # show_disk_partitions()
    show_processes()
