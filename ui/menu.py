from rich.console import Console
from rich.panel import Panel
from ui.style import divider

console = Console()

def main_menu():
    console.print(Panel.fit("[bold cyan]Pattern Labs CLI[/bold cyan]", style="bold blue"))
    console.print(divider())
    console.print("[1] Triangle", style="bold yellow")
    console.print("[2] Pyramid", style="bold yellow")
    console.print("[3] Diamond", style="bold yellow")
    console.print("[4] Hollow Hourglass", style="bold yellow")
    console.print(divider())
    console.print("[Q] Quit", style="bold red")
    return input("\nChoose a pattern: ")
