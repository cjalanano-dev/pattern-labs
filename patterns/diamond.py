from rich.console import Console
from utils.helpers import clear_screen

console = Console()

def draw():
    clear_screen()
    n = int(input("Enter height: "))
    console.print()

    # Upper half
    for i in range(1, n + 1):
        spaces = " " * (n - i)
        stars = "*" * (2 * i - 1)
        console.print(spaces + stars, style="bold yellow")

    # Lower half
    for i in range(n - 1, 0, -1):
        spaces = " " * (n - i)
        stars = "*" * (2 * i - 1)
        console.print(spaces + stars, style="bold yellow")

    input("\nPress Enter to return to menu...")
