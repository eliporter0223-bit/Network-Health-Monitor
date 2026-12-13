# Network Health Monitor

A Python-based network monitoring tool that checks device availability, response time, packet loss, and hostname information.

The program continuously monitors network devices every 60 seconds and saves the results to a CSV file for historical tracking.

## Features

- Detects the computer's current local IP address
- Checks whether network devices are online or offline
- Measures ICMP response time
- Tracks packet loss
- Resolves hostnames
- Continuously monitors devices every 60 seconds
- Logs monitoring results to CSV
- Supports clean shutdown with Ctrl + C

## Technologies Used

- Python
- ICMP / Ping
- Regular Expressions
- CSV Logging
- Socket Networking
- Git and GitHub

## How It Works

The program sends ping requests to monitored devices and analyzes the results.

It records information including:

- Timestamp
- Device name
- IP address
- Hostname
- Online/offline status
- Response time
- Packet loss

Monitoring continues every 60 seconds until the user stops the program.

## Run the Project

Run:

```bash
python main.py
```

To stop monitoring:

```text
Ctrl + C
```

The program will exit with a clean shutdown message.

## Example Output

```text
Device: Google DNS
IP Address: 8.8.8.8
Status: Online
Response Time: 17 ms
Packet Loss: 0%
Hostname: dns.google
```

## Sample Data

`sample_network_log.csv` contains example monitoring results.

The real network log is excluded from GitHub to prevent personal network information from being published.

## What I Learned

This project helped me practice Python automation, network troubleshooting, ICMP monitoring, regular expressions, CSV logging, error handling, and Git version control.
