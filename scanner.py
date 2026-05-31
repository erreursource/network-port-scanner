#!/usr/bin/env python3
import socket
import sys
import re

def resolve_target(target):
    try:
        target = re.sub(r'^https?://', '', target).split('/')[0]
        return socket.gethostbyname(target)
    except:
        return None

def scan_port(ip, port):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)
        return sock.connect_ex((ip, port)) == 0
    except:
        return False
    finally:
        sock.close()

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 scanner.py <domain_or_ip> [start] [end]")
        sys.exit(1)
    target = sys.argv[1]
    ip = resolve_target(target)
    if not ip:
        print(f"Error: Could not resolve {target}")
        sys.exit(1)
    print(f"[*] Scanning {target} ({ip})...")
    start = int(sys.argv[2]) if len(sys.argv)>2 else 1
    end = int(sys.argv[3]) if len(sys.argv)>3 else 1024
    for port in range(start, end + 1):
        if scan_port(ip, port):
            print(f"[✓] Port {port} is OPEN")
    print("[*] Scan finished.")

if __name__ == "__main__":
    main()
