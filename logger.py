

import csv
import os
from datetime import datetime

from config import LOG_FILE


class HoneypotLogger:

    def __init__(self, log_file=None):
        self.log_file = log_file or LOG_FILE
        self._initialize_file()

    def _initialize_file(self):
        if not os.path.exists(self.log_file) or os.path.getsize(self.log_file) == 0:
            with open(self.log_file, "w", newline="", encoding="utf-8") as file:
                writer = csv.writer(file)
                writer.writerow([
                    "Timestamp",
                    "IP Address",
                    "Port",
                    "Status"
                ])

    def log_connection(self, ip_address, port, status="DETECTED"):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        with open(self.log_file, "a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow([
                timestamp,
                ip_address,
                port,
                status
            ])

        print("\n[!] Connection Detected")
        print(f"IP Address: {ip_address}")
        print(f"Port: {port}")
        print(f"Timestamp: {timestamp}")
        print(f"Status: {status}")


if __name__ == "__main__":
    logger = HoneypotLogger()
    logger.log_connection("127.0.0.1", 2222, "TEST")
    print("\n[+] Logger Test Completed")
