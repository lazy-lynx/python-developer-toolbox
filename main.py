import psutil

from modules.cpu_info import show_cpu_monitor
from modules.disk_info import show_disk_info, show_disk_partitions
from modules.network_info import show_network_info
from modules.process_info import show_processes
from modules.system_info import show_system_info

if __name__ == "__main__":
    menu = {
        "1": ("Show System Info", show_system_info),
        "2": ("Show Disk Info", show_disk_info),
        "3": ("Show Disk Partitions", show_disk_partitions),
        "4": ("Show Processes", show_processes),
        "5": ("Show Cpu Monitor", show_cpu_monitor),
        "6": ("Show Network Info", show_network_info),
        "0": ("Exit", None),
    }

    try:
        while True:
            print("\nSelect an option:\n")

            for key, (text, _) in menu.items():
                print(f"{key}. {text}")

            print()

            choice = input("Your choice: ")

            if choice == "0":
                break

            if choice not in menu:
                print("Unknown option")
                continue

            _, func = menu[choice]

            try:
                func()
            except psutil.Error as error:
                print(f"Could not read system data: {type(error).__name__}: {error}")
            except Exception as error:  # noqa: BLE001
                print(f"Something went wrong: {type(error).__name__}: {error}")

            choice = input("\nPress q to go back to the menu: ")

            while choice.lower() != "q":
                choice = input("Press q to go back to the menu: ")

    except KeyboardInterrupt:
        print("\nStopped.")
