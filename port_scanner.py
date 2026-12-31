#!/usr/bin/env python3
"""
Simple TCP port scanner.

Educational tool only. Only scan systems you own or have explicit
written permission to test.
"""

import argparse
import socket
import sys


def scan_port(host: str, port: int, timeout: float = 1.0) -> bool:
    """Return True if the TCP port is open on host, else False."""
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(timeout)
    try:
        result = sock.connect_ex((host, port))
        return result == 0
    except socket.error:
        return False
    finally:
        sock.close()


def resolve_host(host: str) -> str:
    """Resolve a hostname to an IP. Exits with an error if it fails."""
    try:
        return socket.gethostbyname(host)
    except socket.gaierror:
        print(f"[!] Could not resolve host: {host}", file=sys.stderr)
        sys.exit(1)


def parse_ports(port_range: str) -> range:
    """Parse a range like '1-1024' or a single port like '80'."""
    if "-" in port_range:
        start, end = port_range.split("-", 1)
        start, end = int(start), int(end)
        if start > end:
            print(f"[!] Invalid range: {port_range}", file=sys.stderr)
            sys.exit(1)
        return range(start, end + 1)
    port = int(port_range)
    return range(port, port + 1)


def main() -> None:
    parser = argparse.ArgumentParser(description="Simple TCP port scanner.")
    parser.add_argument("host", help="Target hostname or IP address")
    parser.add_argument(
        "-p", "--ports", default="1-1024",
        help="Port or range to scan, e.g. 80 or 1-1024 (default: 1-1024)",
    )
    parser.add_argument(
        "-t", "--timeout", type=float, default=1.0,
        help="Connection timeout in seconds (default: 1.0)",
    )
    args = parser.parse_args()

    ip = resolve_host(args.host)
    ports = parse_ports(args.ports)

    print(f"[*] Scanning {args.host} ({ip})")
    print(f"[*] Ports: {args.ports}")
    print("-" * 40)

    open_ports = []
    for port in ports:
        if scan_port(ip, port, timeout=args.timeout):
            print(f"[+] {port}/tcp open")
            open_ports.append(port)

    print("-" * 40)
    print(f"[*] Done. {len(open_ports)} open port(s) found.")


if __name__ == "__main__":
    main()
