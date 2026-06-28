import socket
import concurrent.futures
from datetime import datetime

SERVICES = {
    21:   "FTP",
    22:   "SSH",
    23:   "Telnet",
    25:   "SMTP",
    53:   "DNS",
    80:   "HTTP",
    110:  "POP3",
    143:  "IMAP",
    443:  "HTTPS",
    445:  "SMB",
    3306: "MySQL",
    3389: "RDP",
    5432: "PostgreSQL",
    6379: "Redis",
    8080: "HTTP-Alt",
    8443: "HTTPS-Alt",
    27017:"MongoDB",
}


def get_service(port: int) -> str:
    return SERVICES.get(port, "Unknown")


def grab_banner(ip: str, port: int, timeout: float) -> str:
    try:
        s = socket.socket()
        s.settimeout(timeout)
        s.connect((ip, port))
        banner = s.recv(1024).decode(errors="ignore").strip()
        s.close()
        return banner[:50] if banner else ""
    except Exception:
        return ""


def scan_port(ip: str, port: int, timeout: float) -> dict:
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(timeout)
        result = s.connect_ex((ip, port))
        s.close()

        if result == 0:
            service = get_service(port)
            banner  = grab_banner(ip, port, timeout)
            return {
                "port":    port,
                "status":  "OPEN",
                "service": service,
                "banner":  banner
            }
        else:
            return {
                "port":    port,
                "status":  "CLOSED",
                "service": get_service(port),
                "banner":  ""
            }
    except Exception:
        return {
            "port":    port,
            "status":  "CLOSED",
            "service": get_service(port),
            "banner":  ""
        }


def scan_target(
    ip:       str,
    ports:    list,
    timeout:  float = 1.0,
    threads:  int   = 100,
    show_closed: bool = False,
    on_result = None
) -> dict:

    results = {}

    with concurrent.futures.ThreadPoolExecutor(max_workers=threads) as executor:
        futures = {
            executor.submit(scan_port, ip, port, timeout): port
            for port in ports
        }

        for future in concurrent.futures.as_completed(futures):
            data = future.result()
            port = data["port"]
            results[port] = data

            if on_result:
                if data["status"] == "OPEN":
                    on_result(data)
                elif show_closed:
                    on_result(data)

    return results
