
import psutil
import time


def get_cpu_info():
    print("\n===== CPU MONITOR =====")
    print("CPU Usage:", psutil.cpu_percent(interval=1), "%")


def get_memory_info():
    print("\n===== RAM MONITOR =====")
    memory = psutil.virtual_memory()
    print("RAM Usage:", memory.percent, "%")


def get_disk_info():
    print("\n===== DISK MONITOR =====")
    disk = psutil.disk_usage("C:\\")
    print("Disk Usage:", disk.percent, "%")


def get_network_info():
    print("\n===== NETWORK MONITOR =====")
    network = psutil.net_io_counters()

    sent = network.bytes_sent / (1024 ** 2)
    received = network.bytes_recv / (1024 ** 2)

    print("Data Sent:", round(sent, 2), "MiB")
    print("Data Received:", round(received, 2), "MiB")


def check_memory_warning():
    print("\n===== MEMORY SECURITY CHECK =====")
    memory = psutil.virtual_memory()

    if memory.percent > 80:
        print("WARNING: High RAM usage!")
    else:
        print("Memory usage is normal.")

    print("Current RAM:", memory.percent, "%")

    def live_cpu_monitor():
     print("\n===== LIVE CPU MONITOR =====")

    try:
        while True:
            cpu = psutil.cpu_percent(interval=1)
            print("CPU Usage:", cpu, "%")
            time.sleep(1)

    except KeyboardInterrupt:
        print("\nCPU monitoring stopped.")

        def live_ram_monitor():
            print("\n===== LIVE RAM MONITOR =====")

    try:
        while True:
            memory = psutil.virtual_memory()

            print("RAM Usage:", memory.percent, "%")
            print("Available RAM:", round(memory.available / (1024 ** 3), 2), "GB")

            time.sleep(2)

    except KeyboardInterrupt:
        print("\nRAM monitoring stopped.")

        def process_monitor():
            print("\n===== RUNNING PROCESSES =====")

    count = 0

    for process in psutil.process_iter(['pid', 'name', 'username']):
        try:
            print(process.info)
            count += 1

            if count == 10:
                break

        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue


        def identify_own_process():
            print("\n===== MY PYTHON PROCESS =====")

    process = psutil.Process()

    print("Process ID:", process.pid)
    print("Process Name:", process.name())
    print("Memory Used:", round(process.memory_info().rss / (1024 ** 2), 2), "MB")

    def detect_high_cpu_processes():
        print("\n===== HIGH CPU PROCESS DETECTION =====")

    processes = list(psutil.process_iter(['pid', 'name']))

    # First measurement
    for process in processes:
        try:
            process.cpu_percent(interval=None)
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

    # Wait for 1 second
    time.sleep(1)

    # Second measurement
    for process in processes:
        try:
            cpu = process.cpu_percent(interval=None)

            if cpu > 50:
                print("\nWARNING: High CPU usage!")
                print("Process:", process.name())
                print("PID:", process.pid)
                print("CPU Usage:", cpu, "%")

        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

    print("\nCPU scan completed.")

    def top_cpu_processes():
        print("\n===== TOP 5 CPU CONSUMING PROCESSES =====")

    processes = list(psutil.process_iter(['pid', 'name']))

    for process in processes:
        try:
            process.cpu_percent(interval=None)
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

    time.sleep(1)

    results = []

    for process in processes:
        try:
            cpu = process.cpu_percent(interval=None)

            results.append({
                "pid": process.pid,
                "name": process.name(),
                "cpu": cpu
            })

        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

    results.sort(key=lambda item: item["cpu"], reverse=True)

    for process in results[:5]:
        print(
            "PID:", process["pid"],
            "| Name:", process["name"],
            "| CPU:", process["cpu"], "%"
        )

    def detect_high_ram_processes():
        print("\n===== HIGH RAM PROCESS DETECTION =====")

    for process in psutil.process_iter(['pid', 'name', 'memory_info']):
        try:
            memory = process.info['memory_info'].rss / (1024 ** 2)

            if memory > 500:
                print("WARNING: High RAM usage!")
                print("Process:", process.info['name'])
                print("PID:", process.info['pid'])
                print("RAM Used:", round(memory, 2), "MB")

        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

    print("RAM scan completed.")

    def top_ram_processes():
        print("\n===== TOP 5 RAM CONSUMING PROCESSES =====")

    results = []

    for process in psutil.process_iter(['pid', 'name', 'memory_info']):
        try:
            memory = process.info['memory_info'].rss / (1024 ** 2)

            results.append({
                "pid": process.info['pid'],
                "name": process.info['name'],
                "ram": round(memory, 2)
            })

        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

    results.sort(key=lambda item: item["ram"], reverse=True)

    for process in results[:5]:
        print(
            "PID:", process["pid"],
            "| Name:", process["name"],
            "| RAM:", process["ram"], "MB"
        )

        def monitor_network():
            print("\n===== NETWORK ACTIVITY MONITOR =====")

    previous = psutil.net_io_counters()

    time.sleep(2)

    current = psutil.net_io_counters()

    sent = (current.bytes_sent - previous.bytes_sent) / (1024 ** 2)
    received = (current.bytes_recv - previous.bytes_recv) / (1024 ** 2)

    print("Data Sent in 2 seconds:", round(sent, 4), "MB")
    print("Data Received in 2 seconds:", round(received, 4), "MB")

    def detect_high_network_activity():
        print("\n===== NETWORK SECURITY ALERT =====")

    previous = psutil.net_io_counters()

    time.sleep(2)

    current = psutil.net_io_counters()

    sent = current.bytes_sent - previous.bytes_sent
    received = current.bytes_recv - previous.bytes_recv

    total_mb = (sent + received) / (1024 ** 2)

    print("Network Traffic:", round(total_mb, 4), "MB")

    if total_mb > 10:
        print("WARNING: High network activity detected!")
    else:
        print("Network activity is normal.")

        def system_health_report():
            print("\n===== SYSTEM HEALTH REPORT =====")

    cpu = psutil.cpu_percent(interval=1)
    ram = psutil.virtual_memory()
    disk = psutil.disk_usage("C:\\")

    print("CPU Usage:", cpu, "%")
    print("RAM Usage:", ram.percent, "%")
    print("Disk Usage:", disk.percent, "%")

    if cpu > 80:
        print("CPU Status: HIGH")
    else:
        print("CPU Status: NORMAL")

    if ram.percent > 80:
        print("RAM Status: HIGH")
    else:
        print("RAM Status: NORMAL")

    if disk.percent > 90:
        print("Disk Status: LOW SPACE WARNING")
    else:
        print("Disk Status: NORMAL")

        def save_system_report():
            print("\n===== SAVING SYSTEM REPORT =====")

    cpu = psutil.cpu_percent(interval=1)
    ram = psutil.virtual_memory()
    disk = psutil.disk_usage("C:\\")

    with open("system_report.txt", "w") as file:
        file.write("===== SYSTEM HEALTH REPORT =====\n")
        file.write(f"CPU Usage: {cpu}%\n")
        file.write(f"RAM Usage: {ram.percent}%\n")
        file.write(f"Disk Usage: {disk.percent}%\n")

    print("Report saved successfully!")


def main():
    print("===== MY SYSTEM MONITOR =====")

    get_cpu_info()
    get_memory_info()
    get_disk_info()
    get_network_info()
    check_memory_warning()

    process_monitor()

    identify_own_process()

    detect_high_cpu_processes()

    top_cpu_processes()

    detect_high_ram_processes()
    
    top_ram_processes()

    monitor_network()

    detect_high_network_activity()

    system_health_report()

    save_system_report()

if __name__ == "__main__":
    main()
