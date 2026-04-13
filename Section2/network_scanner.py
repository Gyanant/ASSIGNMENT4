import socket
import time

target = input("Enter target IP: ")
ports_input = input("Enter ports (comma-separated): ")

ports = [int(p.strip()) for p in ports_input.split(",")]
start_time = time.time()

open_ports = 0

with open("scan_results.txt", "w") as file:
    file.write(f"Scanning {target}\n")
    file.write("-" * 30 + "\n")

    for port in ports:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)

        result = sock.connect_ex((target, port))

        if result == 0:
            status = "OPEN"
            open_ports += 1
        else:
            status = "CLOSED"

        output = f"Port {port}: {status}"
        print(output)
        file.write(output + "\n")

        sock.close()

    end_time = time.time()
    duration = end_time - start_time

    file.write("-" * 30 + "\n")
    file.write(f"Total OPEN ports: {open_ports}\n")
    file.write(f"Scan Duration: {duration:.2f} seconds\n")

print(f"\nScan completed in {duration:.2f} seconds")