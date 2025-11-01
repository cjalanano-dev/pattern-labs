from rich.console import Console
from utils.helpers import clear_screen

console = Console()

def draw():
    clear_screen()
    n = int(input("Enter height: "))
    console.print()
    for i in range(1, n + 1):
        spaces = " " * (n - i)
        stars = "*" * (2 * i - 1)
        console.print(spaces + stars, style="bold magenta")
    input("\nPress Enter to return to menu...")
