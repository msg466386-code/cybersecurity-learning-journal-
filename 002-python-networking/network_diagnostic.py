
import subprocess
import platform

def check_host(host):
    print(f"\nChecking host: {host}")

    if platform.system().lower() == "windows":
        command = ["ping", "-n", "2", host]
    else:
        command = ["ping", "-c", "2", host]

    result = subprocess.run(
        command,
        capture_output=True,
        text=True
    )

    if result.returncode == 0:
        print(f"[ONLINE] {host} responded.")
    else:
        print(f"[NO RESPONSE] {host}")

    print(result.stdout)

print("=== CYBERSECURITY NETWORK DIAGNOSTIC ===")

check_host("127.0.0.1")
check_host("192.168.0.1")

print("\nDiagnostic completed.")
