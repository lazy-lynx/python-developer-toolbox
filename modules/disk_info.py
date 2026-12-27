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


def get_disk_partitions():
    partitions = psutil.disk_partitions()
    disk_partitions = []

    for partition in partitions:
        if partition.device.startswith("/dev/loop"):
            continue

        disk_partitions.append(
            {
                "device": partition.device,
                "mountpoint": partition.mountpoint,
                "fstype": partition.fstype,
                "opts": partition.opts,
                "access_mode": get_access_mode(partition.opts),
            }
        )

    return disk_partitions


def get_partition_usage(mountpoint):
    try:
        partition_usage = psutil.disk_usage(mountpoint)
        return {
            "total": partition_usage.total,
            "used": partition_usage.used,
            "free": partition_usage.free,
            "percent": partition_usage.percent,
        }
    except OSError:
        return None


def show_disk_partitions():
    print("\n=== DISK PARTITIONS ===")
    partitions = get_disk_partitions()

    for partition in partitions:
        print(f"Device: {partition['device']} ({partition['access_mode']})")
        print(f"Mountpoint: {partition['mountpoint']}")
        print(f"File system type: {partition['fstype']}")
        print(f"Options: {partition['opts']}")

        print("--- Partition Usage ---")

        disk_usage = get_partition_usage(partition["mountpoint"])

        if disk_usage is None:
            print("Unable to access partition")
        else:
            print(f"Total Size: {disk_usage['total'] / GIB:.2f} GiB")
            print(f"Used: {disk_usage['used'] / GIB:.2f} GiB")
            print(f"Free: {disk_usage['free'] / GIB:.2f} GiB")
            print(f"Usage: {disk_usage['percent']}%")

        print("-" * 30)
