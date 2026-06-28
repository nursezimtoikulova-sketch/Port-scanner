from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich import box

console = Console()


def print_banner():
    console.print(Panel.fit(
        "[bold cyan]Port Scanner[/bold cyan]\n"
        "[white]CLI Network Port Scanner[/white]\n"
        "[dim]Built with Python | WSL Ubuntu[/dim]",
        border_style="cyan"
    ))


def print_result(port, status, service, banner=""):
    if status == "OPEN":
        console.print(
            f"  [bold green]OPEN[/bold green]   "
            f"[cyan]{port:<6}[/cyan]  "
            f"[yellow]{service:<12}[/yellow]  "
            f"[dim]{banner}[/dim]"
        )
    else:
        console.print(
            f"  [dim red]CLOSED[/dim red] "
            f"[dim]{port:<6}[/dim]  "
            f"[dim]{service:<12}[/dim]"
        )


def print_summary(results: dict):
    console.print()
    table = Table(
        title="📊 Scan Summary",
        box=box.ROUNDED,
        border_style="cyan",
        title_style="bold cyan"
    )

    table.add_column("Port",    style="bold cyan",   width=8)
    table.add_column("Status",  style="bold",        width=10)
    table.add_column("Service", style="bold yellow", width=15)
    table.add_column("Info",    style="dim",         width=30)

    open_count = 0

    for port, data in sorted(results.items()):
        status  = data["status"]
        service = data["service"]
        info    = data.get("banner", "")

        if status == "OPEN":
            open_count += 1
            table.add_row(
                str(port),
                "[bold green]OPEN[/bold green]",
                service,
                info
            )
        else:
            table.add_row(
                str(port),
                "[dim red]CLOSED[/dim red]",
                service,
                ""
            )

    table.add_section()
    table.add_row(
        "",
        f"[bold green]{open_count} OPEN[/bold green]",
        "",
        f"[dim]of {len(results)} scanned[/dim]"
    )

    console.print(table)
