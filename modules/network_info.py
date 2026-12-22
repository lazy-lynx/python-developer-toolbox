import psutil

from modules.utils import MIB


def show_network_info():
    print("\n=== NETWORK INFO ===")
    net = psutil.net_io_counters()

    bytes_sent = f"Data sent: {net.bytes_sent / MIB:.2f} MiB"
    bytes_recv = f"Data received: {net.bytes_recv / MIB:.2f} MiB"
    packets_sent = f"Packets sent: {net.packets_sent}"
    packets_recv = f"Packets received: {net.packets_recv}"

    print(bytes_sent)
    print(bytes_recv)
    print(packets_sent)
    print(packets_recv)
