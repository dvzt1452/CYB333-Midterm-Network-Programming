
import socket
import time
from datetime import datetime

AUTHORIZED_TARGETS = {
    "127.0.0.1",
    "scanme.nmap.org",
    "192.0.2.1"  # Reserved address used for unreachable-host testing
}

TIMEOUT = 1
DELAY = 0.05


def validate_ports(start_port, end_port):
    if not (1 <= start_port <= 65535):
        raise ValueError("Starting port must be between 1 and 65535.")

    if not (1 <= end_port <= 65535):
        raise ValueError("Ending port must be between 1 and 65535.")

    if start_port > end_port:
        raise ValueError("Starting port cannot be greater than ending port.")


def scan_port(target, port):
    # Create a TCP socket for the scan
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(TIMEOUT)

    try:
        result = sock.connect_ex((target, port))

        if result == 0:
            print(f"[OPEN]   Port {port}")
            return True
        else:
            print(f"[CLOSED] Port {port}")
            return False

    except socket.timeout:
        print(f"[TIMEOUT] Port {port}")

    except socket.gaierror:
        print("Error: Unable to resolve hostname.")

    except OSError as error:
        print(f"Scan error on port {port}: {error}")

    finally:
        sock.close()

    return False


def start_scanner():
    print("=" * 50)
    print("        PYTHON TCP PORT SCANNER")
    print("=" * 50)

    target = input("Enter target (127.0.0.1, scanme.nmap.org, or 192.0.2.1): ").strip()

    if target not in AUTHORIZED_TARGETS:
        print("Error: Target not authorized for this assignment.")
        return

    try:
        start_port = int(input("Enter starting port: "))
        end_port = int(input("Enter ending port: "))

        validate_ports(start_port, end_port)

    except ValueError as error:
        print(f"Invalid input: {error}")
        return

    try:
        # Resolve hostname to an IP address
        ip_address = socket.gethostbyname(target)

        print("\nScan starting...")
        print(f"Target: {target} ({ip_address})")
        print(f"Port range: {start_port}-{end_port}")
        print(f"Start time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("-" * 50)

        open_ports = []

        for port in range(start_port, end_port + 1):
            if scan_port(ip_address, port):
                open_ports.append(port)

            # Small delay between attempts
            time.sleep(DELAY)

        print("-" * 50)
        print("Scan completed.")
        print(f"Open ports: {open_ports if open_ports else 'None found'}")
        print(f"End time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

    except socket.gaierror:
        print("Error: Hostname could not be resolved.")

    except OSError as error:
        print(f"Network error: {error}")


if __name__ == "__main__":
    start_scanner()
