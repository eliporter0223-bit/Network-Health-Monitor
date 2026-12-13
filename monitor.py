import re
import socket
import subprocess
import platform
import time
from datetime import datetime
import csv
import os

def get_hostname(ip_address):
    """Attempt to resolve an IP address to a hostname."""

    try:
        hostname = socket.gethostbyaddr(ip_address)[0]
        return hostname

    except socket.herror:
        return "Hostname unavailable"

    except Exception as error:
        return f"Error: {error}"

def get_local_ip():
    """Identify the local IPv4 address used for outbound traffic."""

    try:
        connection = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

        connection.connect(("8.8.8.8", 80))

        local_ip = connection.getsockname()[0]

        connection.close()

        return local_ip

    except OSError as error:
        return f"Unable to determine IP: {error}"


def check_device(ip_address):
    """Check whether a network device is reachable."""

    param = "-n" if platform.system().lower() == "windows" else "-c"

    try:
        result = subprocess.run(
            ["ping", param, "4", ip_address],
            capture_output=True,
            text=True,
            timeout=5
        )

        if result.returncode == 0:
            match = re.search(r"time[=<](\d+)ms", result.stdout)
            loss_match = re.search(r"\((\d+)% loss\)", result.stdout)

            if match:
                response_time = int(match.group(1))
            else:
                response_time = None

            if loss_match:
                packet_loss = int(loss_match.group(1))
            else:
                packet_loss = None

            status = "Online"

        else:
            status = "Offline"
            response_time = None
            packet_loss = 100

    except subprocess.TimeoutExpired:
        status = "Offline"
        response_time = None
        packet_loss = 100

    return {
        "ip": ip_address,
        "status": status,
        "response_time_ms": response_time,
        "packet_loss": packet_loss,
        "checked_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

def log_result(device_name, result, hostname):
    """Append network monitoring results to a CSV file."""

    filename = "network_log.csv"

    file_exists = os.path.isfile(filename)

    with open(filename, mode="a", newline="", encoding="utf-8") as file:

        fieldnames = [
            "timestamp",
            "device",
            "ip",
            "hostname",
            "status",
            "response_time_ms",
            "packet_loss"
        ]

        writer = csv.DictWriter(file, fieldnames=fieldnames)

        if not file_exists or os.path.getsize(filename) == 0:
            writer.writeheader()

        writer.writerow({
            "timestamp": result["checked_at"],
            "device": device_name,
            "ip": result["ip"],
            "hostname": hostname,
            "status": result["status"],
            "response_time_ms": result["response_time_ms"],
            "packet_loss": result["packet_loss"]
        })