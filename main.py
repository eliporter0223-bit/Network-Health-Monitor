from monitor import check_device, get_hostname, get_local_ip, log_result
import time

# Automatically detect current local IP
local_ip = get_local_ip()

# Devices we want to monitor
devices = [
    {
        "name": "My Computer",
        "ip": local_ip
    },
    {
        "name": "Google DNS",
        "ip": "8.8.8.8"
    }
]

# Application header
try:
    while True:

        print("\n======================================")
        print("       NETWORK HEALTH MONITOR")
        print("======================================")

        for device in devices:

            result = check_device(device["ip"])
            hostname = get_hostname(device["ip"])

            log_result(device["name"], result, hostname)

            print(f"\nDevice: {device['name']}")
            print(f"IP Address: {result['ip']}")
            print(f"Status: {result['status']}")
            print(f"Response Time: {result['response_time_ms']} ms")
            print(f"Packet Loss: {result['packet_loss']}%")
            print(f"Last Checked: {result['checked_at']}")
            print(f"Hostname: {hostname}")

            print("--------------------------------------")

        print("\nWaiting 60 seconds before next check...")
        time.sleep(60)

except KeyboardInterrupt:
    print("\nMonitoring stopped by user.")