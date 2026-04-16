import csv
import os
import time
from datetime import datetime

import psutil

CSV_FILE = "stats.csv"
INTERVAL = 10


def write_stats():
    file_exists = os.path.isfile(CSV_FILE)
    with open(CSV_FILE, "a", newline="") as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(["timestamp", "cpu_percent", "ram_percent", "disk_percent"])
        timestamp = datetime.now().isoformat()
        cpu = psutil.cpu_percent(interval=1)
        ram = psutil.virtual_memory().percent
        disk = psutil.disk_usage("/").percent
        writer.writerow([timestamp, cpu, ram, disk])
        print(f"{timestamp} | CPU: {cpu}% | RAM: {ram}% | Disk: {disk}%")


if __name__ == "__main__":
    print(f"Monitoring started. Writing to {CSV_FILE} every {INTERVAL}s. Ctrl+C to stop.")
    while True:
        write_stats()
        time.sleep(INTERVAL)
