import subprocess
import platform
import re

def check_host(host):
    print(f"\nChecking host: {host}")

    if platform.system().lower() == "windows":
        command = ["ping", "-n", "4", host]
    else:
        command = ["ping", "-c", "4", host]

    result = subprocess.run(
        command,
        capture_output=True,
        text=True
    )

    output = result.stdout
    print(output)

    sent = re.search(r"Sent = (\d+)", output)
    received = re.search(r"Received = (\d+)", output)
    lost = re.search(r"Lost = (\d+)", output)

    latency = re.search(
        r"Minimum = (\d+)ms, Maximum = (\d+)ms, Average = (\d+)ms",
        output
    )

    if sent and received and lost:
        print("Packets sent:", sent.group(1))
        print("Packets received:", received.group(1))
        print("Packets lost:", lost.group(1))

    if latency:
        print("Minimum latency:", latency.group(1), "ms")
        print("Maximum latency:", latency.group(2), "ms")
        print("Average latency:", latency.group(3), "ms")

    print("-" * 40)


print("=== NETWORK PERFORMANCE ANALYZER ===")

hosts = ["127.0.0.1", "192.168.0.1", "google.com"]

for host in hosts:
    check_host(host)

print("\nAnalysis completed.")