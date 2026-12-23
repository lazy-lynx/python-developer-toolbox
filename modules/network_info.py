import psutil

from modules.utils import MIB


def get_network_info():
    net = psutil.net_io_counters()

    return {
        "bytes_sent": net.bytes_sent,
        "bytes_recv": net.bytes_recv,
        "packets_sent": net.packets_sent,
        "packets_recv": net.packets_recv,
    }


def show_network_info():
    print("\n=== NETWORK INFO ===")
    network_info = get_network_info()

    bytes_sent = f"Data sent: {network_info['bytes_sent'] / MIB:.2f} MiB"
    bytes_recv = f"Data received: {network_info['bytes_recv'] / MIB:.2f} MiB"
    packets_sent = f"Packets sent: {network_info['packets_sent']}"
    packets_recv = f"Packets received: {network_info['packets_recv']}"

    print(bytes_sent)
    print(bytes_recv)
    print(packets_sent)
    print(packets_recv)
