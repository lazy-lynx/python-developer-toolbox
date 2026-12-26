import psutil

from modules.utils import GIB


def get_disk_info():
    disk = psutil.disk_usage("/")

    return {
        "total": disk.total,
        "used": disk.used,
        "free": disk.free,
        "percent": disk.percent,
    }


def show_disk_info():
    disk = get_disk_info()

    disk_total = disk["total"] / GIB
    disk_used = disk["used"] / GIB
    disk_free = disk["free"] / GIB

    print("\n=== DISK INFORMATION ===")
    print(f"Total: {disk_total:.2f} GiB")
    print(f"Used: {disk_used:.2f} GiB")
    print(f"Free: {disk_free:.2f} GiB")
    print(f"Usage: {disk['percent']}%")


def get_access_mode(opts):
    options = opts.split(",")

    if "ro" in options:
        return "Read-Only"
    else:
        return "Read/Write"


def show_disk_partitions():
    print("\n=== DISK PARTITIONS ===")
    partitions = psutil.disk_partitions()

    for partition in partitions:
        partition_device = partition.device

        if partition_device.startswith("/dev/loop"):
            continue

        access_mode = get_access_mode(partition.opts)

        print(f"Partition: {partition_device} ({access_mode})")
        print(f"Device: {partition.device}")
        print(f"Mountpoint: {partition.mountpoint}")
        print(f"File system type: {partition.fstype}")
        print(f"Options: {partition.opts}")

        try:
            partition_usage = psutil.disk_usage(partition.mountpoint)
            print(f"Total Size: {partition_usage.total / GIB:.2f} GiB")
            print(f"Used: {partition_usage.used / GIB:.2f} GiB")
            print(f"Free: {partition_usage.free / GIB:.2f} GiB")
            print(f"Usage: {partition_usage.percent}%")
        except OSError as error:
            print(f"Unable to access partition: {error}")

        print("-" * 30)
