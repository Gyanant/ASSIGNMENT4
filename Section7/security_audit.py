import socket
import datetime

# Simple vulnerability database (hardcoded)
vuln_db = {
    21: ("FTP", "Anonymous login vulnerability"),
    22: ("SSH", "Brute-force attack possible"),
    80: ("HTTP", "XSS / SQL Injection possible"),
    443: ("HTTPS", "SSL/TLS misconfiguration possible")
}

# Function to scan port
def scan_port(ip, port):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(1)

    result = sock.connect_ex((ip, port))
    sock.close()

    return result == 0  # True if open


# Function to identify service
def get_service(port):
    return vuln_db.get(port, ("Unknown", "No data"))


# Main function
def main():
    target = input("Enter target IP: ")

    ports = [21, 22, 80, 443]
    results = []

    print(f"\nScanning {target}...\n")

    for port in ports:
        is_open = scan_port(target, port)

        if is_open:
            service, vuln = get_service(port)
            status = "OPEN"
            print(f"Port {port}: OPEN ({service})")
        else:
            service, vuln = get_service(port)
            status = "CLOSED"
            print(f"Port {port}: CLOSED")

        results.append((port, status, service, vuln if is_open else "N/A"))

    # Generate HTML report
    filename = f"report_{target}.html"
    now = datetime.datetime.now()

    with open(filename, "w") as f:
        f.write(f"""
        <html>
        <head>
            <title>Security Audit Report</title>
            <style>
                body {{ font-family: Arial; }}
                table {{ border-collapse: collapse; width: 70%; }}
                th, td {{ border: 1px solid black; padding: 10px; }}
                th {{ background-color: #f2f2f2; }}
            </style>
        </head>
        <body>
            <h2>Security Audit Report</h2>
            <p><b>Target:</b> {target}</p>
            <p><b>Date:</b> {now}</p>

            <table>
                <tr>
                    <th>Port</th>
                    <th>Status</th>
                    <th>Service</th>
                    <th>Vulnerability</th>
                </tr>
        """)

        for r in results:
            f.write(f"""
                <tr>
                    <td>{r[0]}</td>
                    <td>{r[1]}</td>
                    <td>{r[2]}</td>
                    <td>{r[3]}</td>
                </tr>
            """)

        f.write("""
            </table>
        </body>
        </html>
        """)

    print(f"\nReport generated: {filename}")


if __name__ == "__main__":
    main()