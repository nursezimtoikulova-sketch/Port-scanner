import socket
import click
from datetime import datetime
from display import print_banner, print_result, print_summary, console
from scanner import scan_target


def resolve_host(host: str) -> str:
    try:
        return socket.gethostbyname(host)
    except socket.gaierror:
        return None


def parse_ports(ports_str: str, top: int) -> list:
    TOP_PORTS = [
        21, 22, 23, 25, 53, 80, 110,
        143, 443, 445, 3306, 3389, 5432,
        6379, 8080, 8443, 27017
    ]

    if top:
        return TOP_PORTS

    if not ports_str:
        return list(range(1, 1025))

    ports = []
    for part in ports_str.split(","):
        part = part.strip()
        if "-" in part:
            start, end = part.split("-")
            ports.extend(range(int(start), int(end) + 1))
        else:
            ports.append(int(part))
    return ports


@click.command()
@click.argument("target")
@click.option("-p", "--ports", default=None,
              help="Ports to scan: 80,443 or 1-1024")
@click.option("-t", "--timeout", default=1.0,
              help="Timeout per port (default: 1.0)")
@click.option("-T", "--threads", default=100,
              help="Number of threads (default: 100)")
@click.option("--top", is_flag=True,
              help="Scan top common ports only")
@click.option("--show-closed", is_flag=True,
              help="Show closed ports too")
def main(target, ports, timeout, threads, top, show_closed):
    """
    \b
    Port Scanner — CLI Network Port Scanner
    ========================================
    Examples:
      venv/bin/python main.py 127.0.0.1
      venv/bin/python main.py 127.0.0.1 --top
      venv/bin/python main.py 127.0.0.1 -p 80,443,22
      venv/bin/python main.py 127.0.0.1 -p 1-1024
      venv/bin/python main.py scanme.nmap.org --top
      venv/bin/python main.py 127.0.0.1 --show-closed
    """
    print_banner()

    # Resolve hostname
    ip = resolve_host(target)
    if not ip:
        console.print(f"[red]Cannot resolve host: {target}[/red]")
        return

    port_list = parse_ports(ports, top)

    console.print(
        f"\n[bold green]🎯 Scan Started[/bold green]\n"
        f"  Target    : [cyan]{target}[/cyan] ([cyan]{ip}[/cyan])\n"
        f"  Ports     : [cyan]{len(port_list)} ports[/cyan]\n"
        f"  Timeout   : [cyan]{timeout}s[/cyan]\n"
        f"  Threads   : [cyan]{threads}[/cyan]\n"
        f"  Started   : [cyan]{datetime.now().strftime('%H:%M:%S')}[/cyan]\n"
    )
    console.print("[dim]Scanning...[/dim]\n")

    def on_result(data):
        print_result(
            data["port"],
            data["status"],
            data["service"],
            data.get("banner", "")
        )

    results = scan_target(
        ip=ip,
        ports=port_list,
        timeout=timeout,
        threads=threads,
        show_closed=show_closed,
        on_result=on_result
    )

    print_summary(results)

    end_time = datetime.now().strftime("%H:%M:%S")
    console.print(
        f"\n[dim]Scan completed at {end_time}[/dim]"
    )


if __name__ == "__main__":
    main()
